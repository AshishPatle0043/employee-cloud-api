
from datetime import datetime
from decimal import Decimal

from pydantic import (
    BaseModel,
    EmailStr,
    Field,
    ConfigDict
)


class EmployeeBase(BaseModel):

    name: str = Field(min_length=2, max_length=100)

    email: EmailStr

    department: str = Field(
        min_length=1,
        max_length=100
    )

    designation: str = Field(
        min_length=1,
        max_length=100
    )

    salary: Decimal = Field(
        ge=0,
        max_digits=12,
        decimal_places=2
    )

    phone: str | None = Field(
        default=None,
        max_length=20
    )


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeUpdate(EmployeeBase):
    pass


class EmployeeResponse(EmployeeBase):

    id: int

    document_key: str | None = None

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
