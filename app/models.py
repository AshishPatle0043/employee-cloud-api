
from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    DateTime
)
from sqlalchemy.sql import func

from app.database import Base


class Employee(Base):

    __tablename__ = "employees"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(String(100), nullable=False)

    email = Column(
        String(150),
        unique=True,
        index=True,
        nullable=False
    )

    department = Column(String(100), nullable=False)

    designation = Column(String(100), nullable=False)

    salary = Column(Numeric(12, 2), nullable=False)

    phone = Column(String(20), nullable=True)

    document_key = Column(String(500), nullable=True)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )
