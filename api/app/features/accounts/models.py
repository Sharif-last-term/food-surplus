from typing import Literal

from pydantic import BaseModel, SecretStr

from app.fields import Text

Role = Literal["donor", "institution", "reviewer", "coordinator", "admin", "driver"]


class Account(BaseModel):
    id: int
    role: Role


class SignIn(BaseModel):
    email: Text
    password: SecretStr
