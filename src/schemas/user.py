from pydantic import BaseModel, ConfigDict


class UserBase(BaseModel):
    hourly_rate: int | None = None
    staff_name: str | None = None


class UserCreate(UserBase):
    username: str
    telegram_id: int


class UserUpdate(UserBase):
    model_config = ConfigDict(extra="forbid")

class UserResponse(UserBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
