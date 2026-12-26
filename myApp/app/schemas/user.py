from pydantic import BaseModel, Field, EmailStr
import uuid
from dataclasses import dataclass, field, asdict

class SignUp(BaseModel):
    username: str = Field(min_length=3, max_length=18)
    nickname: str = Field(min_length=3, max_length=18)
    password: str = Field(min_length=5)
    bio: str | None = "Hi"
    email: EmailStr | None = None

class LogIn(BaseModel):
    username: str = Field(min_length=3, max_length=18)
    password: str = Field(min_length=5)

@dataclass
class PrivateBio:
    username: str
    nickname: str
    bio: str
    hashed_pw: str
    email: EmailStr | None = None
    account_id: uuid.UUID=field(default_factory=uuid.uuid4)

@dataclass
class PublicBio:
    nickname: str
    bio: str

    @property
    def get_dict(self):
        return asdict(self)