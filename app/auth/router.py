from fastapi import APIRouter, Depends

from app.auth.deps import get_current_user
from app.auth.models import UserModel, UserResponse

router = APIRouter()


@router.get("/me", response_model=UserResponse)
async def get_user(user: UserModel = Depends(get_current_user)):
    return UserResponse(**user.model_dump())
