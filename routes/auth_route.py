from fastapi import APIRouter, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

security = HTTPBearer()


# Temporary JWT validation dependency for testing
def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    from services.auth_service import verify_google_token

    token = credentials.credentials

    payload = verify_google_token(token)

    return payload


# Public route
@router.get("/test")
async def test_auth():
    return {
        "message": "Authentication routes are working"
    }


# Protected route
@router.get("/me")
async def get_current_user(
    payload: dict = Depends(verify_token)
):
    return {
        "message": "Authentication successful",
        "user": payload
    }
