from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from schemas.user_model import User
from utils.security import (
    verify_google_token,
    create_access_token
)
from config import config


def google_login(db: Session, google_token: str):

    # Step 1: Verify Google ID token
    google_user = verify_google_token(google_token)

    google_id = google_user["sub"]
    email = google_user["email"].lower()

    full_name = google_user.get("name")
    profile_picture = google_user.get("picture")

    # Step 2: Find existing user using Google ID
    user = db.query(User).filter(
        User.google_id == google_id
    ).first()

    # Step 3: Create user if this is the first login
    if not user:

        # Avoid linking a different Google account to an existing email
        existing_email_user = db.query(User).filter(
            User.email == email
        ).first()

        if existing_email_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="An account with this email already exists."
            )

        user = User(
            google_id=google_id,
            email=email,
            full_name=full_name,
            profile_picture=profile_picture
        )

        db.add(user)

        try:
            db.commit()
            db.refresh(user)

        except IntegrityError:
            db.rollback()

            # Handle a possible concurrent first login
            user = db.query(User).filter(
                User.google_id == google_id
            ).first()

            if not user:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Unable to create account. Please try again."
                )

    # Step 4: Check whether the account is active
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Your FinPilot account is inactive."
        )

    # Step 5: Generate FinPilot JWT
    access_token = create_access_token(str(user.id))

    # Step 6: Return authentication result
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": config.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        "user": user
    }