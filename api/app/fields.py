"""Input types shared by the feature models."""

from typing import Annotated

from pydantic import Field, StringConstraints

Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=500)]
# PostgreSQL integer limit
Portions = Annotated[int, Field(gt=0, le=2_147_483_647)]
