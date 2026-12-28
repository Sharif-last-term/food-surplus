"""Input types shared by the feature models."""

from typing import Annotated

from pydantic import BeforeValidator, Field, StringConstraints

# Persian and Arabic digits
DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")


def latin_digits(value: object) -> object:
    if isinstance(value, bool):
        raise ValueError("A boolean is not a portion count")
    return value.translate(DIGITS) if isinstance(value, str) else value


Text = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=500, pattern=r"^[^\x00]*$")
]
# PostgreSQL integer limit
Portions = Annotated[int, BeforeValidator(latin_digits), Field(gt=0, le=2_147_483_647)]
