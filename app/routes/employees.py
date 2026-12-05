
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    UploadFile,
    File,
    Query
)

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models import Employee
from app.schemas import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse
)

from app.services.s3_service import (
    upload_document,
    generate_document_url
)

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


def find_employee(employee_id: int, db: Session):

    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


def save_employee(db: Session):

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Employee email already exists"
        )


# CREATE EMPLOYEE

@router.post(
    "/",
    response_model=EmployeeResponse,
    status_code=201
)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):

    new_employee = Employee(
        **employee.model_dump()
    )

    db.add(new_employee)

    save_employee(db)

    db.refresh(new_employee)

    return new_employee


# GET ALL EMPLOYEES

@router.get(
    "/",
    response_model=list[EmployeeResponse]
)
def get_employees(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    department: str | None = None,
    search: str | None = None,
    db: Session = Depends(get_db)
):

    query = db.query(Employee)

    if department:
        query = query.filter(
            Employee.department == department
        )

    if search:
        query = query.filter(
            Employee.name.contains(
                search,
                autoescape=True
            )
        )

    return query.order_by(
        Employee.id
    ).offset(skip).limit(limit).all()


# GET EMPLOYEE BY ID

@router.get(
    "/{employee_id}",
    response_model=EmployeeResponse
)
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):

    return find_employee(employee_id, db)


# UPDATE EMPLOYEE

@router.put(
    "/{employee_id}",
    response_model=EmployeeResponse
)
def update_employee(
    employee_id: int,
    employee_data: EmployeeUpdate,
    db: Session = Depends(get_db)
):

    employee = find_employee(employee_id, db)

    for key, value in employee_data.model_dump().items():
        setattr(employee, key, value)

    save_employee(db)

    db.refresh(employee)

    return employee


# DELETE EMPLOYEE

@router.delete("/{employee_id}")
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):

    employee = find_employee(employee_id, db)

    db.delete(employee)

    db.commit()

    return {
        "message": "Employee deleted successfully"
    }


# UPLOAD EMPLOYEE DOCUMENT TO AWS S3

@router.post("/{employee_id}/document")
def upload_employee_document(
    employee_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    employee = find_employee(employee_id, db)

    document_key = upload_document(
        file,
        employee_id
    )

    employee.document_key = document_key

    db.commit()

    return {
        "message": "Document uploaded successfully",
        "document_key": document_key
    }


# GET TEMPORARY DOCUMENT DOWNLOAD URL

@router.get("/{employee_id}/document")
def get_employee_document(
    employee_id: int,
    db: Session = Depends(get_db)
):

    employee = find_employee(employee_id, db)

    if not employee.document_key:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    url = generate_document_url(
        employee.document_key
    )

    return {
        "download_url": url,
        "expires_in": 300
    }
