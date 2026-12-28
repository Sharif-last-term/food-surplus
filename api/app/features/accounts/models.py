from typing import Literal

from pydantic import BaseModel, Field, SecretStr, field_validator

from app.fields import Text

Role = Literal["donor", "institution", "reviewer", "coordinator", "admin", "driver"]


class Account(BaseModel):
    id: int
    role: Role


class SignIn(BaseModel):
    email: Text = Field(max_length=254, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    password: SecretStr = Field(min_length=15, max_length=256)

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        local, domain = value.split("@")
        if local.startswith(".") or local.endswith(".") or ".." in local or len(local) > 64:
            raise ValueError("Invalid email address")
        for label in domain.split("."):
            if not label or len(label) > 63 or label.startswith("-") or label.endswith("-"):
                raise ValueError("Invalid domain label")
            if not label.isascii() or not label.replace("-", "").isalnum():
                raise ValueError("Invalid domain label")
        return value.lower()


class Registration(SignIn):
    display_name: Text
    role: Literal["donor", "institution"]
