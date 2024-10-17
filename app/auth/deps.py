from fastapi import HTTPException, Security, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.auth.models import UserModel
from app.auth.services import decode_token


async def get_current_user(
    authorization: HTTPAuthorizationCredentials = Security(HTTPBearer()),
) -> UserModel:
    token = authorization.credentials
    decoded_token = decode_token(token)
    email = decoded_token.get("email")
    if email is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid token")
    return UserModel(email=email)
