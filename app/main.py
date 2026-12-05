# from fastapi import FastAPI

# app = FastAPI(
#     title="Employee Cloud API",
#     version="1.0.0"
# )

# @app.get("/")
# def home():
#     return {
#         "message": "Employee Cloud API is running"
#     }

# @app.get("/health")
# def health():
#     return {"status": "healthy"}


from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.database import engine, Base
from app import models
from app.routes import employees


@asynccontextmanager
async def lifespan(app: FastAPI):

    Base.metadata.create_all(bind=engine)

    yield

    engine.dispose()


app = FastAPI(
    title="Employee Cloud API",
    description=(
        "Employee Management System using "
        "FastAPI, MySQL, Docker and AWS"
    ),
    version="1.0.0",
    lifespan=lifespan
)


app.include_router(employees.router)


@app.get("/", tags=["Home"])
def home():

    return {
        "message": "Welcome to Employee Cloud API",
        "version": "1.0.0",
        "documentation": "/docs"
    }


@app.get("/health", tags=["Health"])
def health_check():

    try:

        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except SQLAlchemyError:

        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )
