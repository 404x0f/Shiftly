from pydantic import BaseModel, ConfigDict


class UserBase(BaseModel):
    telegram_id: int
    username: str
    hourly_rate: int | None = None
    staff_name: str | None = None


class UserCreate(UserBase):
    pass


class UserUpdate(UserBase):
    model_config = ConfigDict(extra="forbid")

class UserResponse(UserBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
