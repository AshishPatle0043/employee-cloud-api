# Employee Cloud API

<<<<<<< HEAD
A cloud-based Employee Management REST API developed using Python FastAPI, MySQL, Docker and Amazon Web Services.

## Features

- Employee CRUD operations
- Employee search and department filtering
- Pagination
- Request validation
- Swagger API documentation
- AWS S3 document upload integration
- Temporary document download URLs
- Database health monitoring
- Docker containerization
- Automated testing using Pytest
- GitHub Actions CI/CD workflow

## Technology Stack

- Python 3.12
- FastAPI
- SQLAlchemy
- MySQL
- Pydantic
- Docker and Docker Compose
- Git and GitHub
- Pytest
- AWS EC2
- AWS RDS
- AWS S3
- AWS ECR
- AWS IAM
- AWS Systems Manager
=======
A cloud-based Employee Management API built using Python FastAPI and Docker, designed for deployment on AWS Cloud.

## Current Features

- FastAPI REST API
- Swagger API documentation
- Health check endpoint
- Docker containerization

## Planned Features

- Employee CRUD operations
- MySQL database integration
- AWS EC2 deployment
- AWS RDS database integration
- AWS S3 document storage
- AWS ECR container registry
- GitHub Actions CI/CD pipeline
- AWS CloudWatch monitoring

## Technology Stack

- Python
- FastAPI
- MySQL (planned)
- Docker
- Git and GitHub
- Amazon Web Services (AWS)
>>>>>>> 978ffc7d56d17a04c9539f5da008ff20184d1bc4

## Clone Repository

```bash
git clone https://github.com/AshishPatle0043/employee-cloud-api.git
cd employee-cloud-api
```

<<<<<<< HEAD
## Environment Configuration

Copy `.env.example` to `.env` and configure your database credentials.

## Run Using Docker Compose

```bash
docker compose up --build -d
=======
## Run Using Docker

```bash
docker build -t employee-cloud-api .
docker run -d -p 8000:8000 --name employee-api employee-cloud-api
>>>>>>> 978ffc7d56d17a04c9539f5da008ff20184d1bc4
```

## API Documentation

http://localhost:8000/docs

## Health Check

http://localhost:8000/health

<<<<<<< HEAD
## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Home |
| GET | /health | Application health |
| POST | /employees/ | Create employee |
| GET | /employees/ | List employees |
| GET | /employees/{id} | Get employee |
| PUT | /employees/{id} | Update employee |
| DELETE | /employees/{id} | Delete employee |
| POST | /employees/{id}/document | Upload document |
| GET | /employees/{id}/document | Download document URL |

## Automated Testing

```bash
pip install -r requirements.txt
python -m pytest -v
```

## AWS Deployment

The application supports deployment on AWS EC2 using Docker, AWS RDS for database storage, AWS S3 for employee documents and AWS ECR for container images.

GitHub Actions supports automated testing and deployment after the required AWS resources and IAM roles have been configured.

## Security

This project is intended for learning and demonstration. Authentication, authorization, HTTPS and production security controls must be implemented before public deployment or processing real employee information.

## Author

Ashish Patle
=======
## Project Objective

To gain practical experience in backend development, cloud computing, containerization, CI/CD, and DevOps practices.

## Author

Ashish Patle
>>>>>>> 978ffc7d56d17a04c9539f5da008ff20184d1bc4
