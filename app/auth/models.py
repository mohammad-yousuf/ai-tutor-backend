from pydantic import BaseModel


class UserBase(BaseModel):
    email: str


class UserModel(UserBase):
    pass


class UserResponse(UserBase):
    pass
