from datetime import datetime, timedelta, timezone
from typing import Any

import jwt
from fastapi import HTTPException, status
from google.auth.exceptions import GoogleAuthError
from google.auth.transport import requests
from google.oauth2 import id_token

from config import Config


# --------------------------------------------------
# 1. Verify Google ID Token
# --------------------------------------------------

def verify_google_token(token: str) -> dict[str, Any]:
    print("token: ",token)
    try:
        print("Configured Client ID:", Config.GOOGLE_CLIENT_ID)
        print("Token received:", bool(token))
        print("Token length:", len(token))
        payload = id_token.verify_oauth2_token(
            token,
            requests.Request(),
            Config.GOOGLE_CLIENT_ID
        )
        print("payload",payload)

        # Verify the token issuer
        if payload.get("iss") not in (
            "accounts.google.com",
            "https://accounts.google.com"
        ):
            raise ValueError("Invalid Google token issuer")

        # Only accept verified email addresses
        if payload.get("email_verified") is not True:
            raise ValueError("Google email is not verified")

        if not payload.get("sub") or not payload.get("email"):
            raise ValueError("Required Google account information missing")

        return payload

    except (ValueError, GoogleAuthError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired Google ID token"
        )


# --------------------------------------------------
# 2. Generate FinPilot JWT Access Token
# --------------------------------------------------

def create_access_token(user_id: str) -> str:

    now = datetime.now(timezone.utc)

    expires_at = now + timedelta(
        minutes=Config.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": user_id,
        "type": "access",
        "iat": now,
        "exp": expires_at
    }

    token = jwt.encode(
        payload,
        Config.JWT_SECRET,
        algorithm=Config.JWT_ALGORITHM
    )

    return token


# --------------------------------------------------
# 3. Validate FinPilot JWT Access Token
# --------------------------------------------------

def decode_access_token(token: str) -> dict[str, Any]:

    try:
        payload = jwt.decode(
            token,
            Config.JWT_SECRET,
            algorithms=Config.JWT_ALGORITHM
        )

        if payload.get("type") != "access":
            raise ValueError("Invalid token type")

        if not payload.get("sub"):
            raise ValueError("User ID missing from token")

        return payload

    except (jwt.InvalidTokenError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired access token",
            headers={"WWW-Authenticate": "Bearer"}
        )
