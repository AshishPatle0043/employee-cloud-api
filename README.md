# Employee Cloud API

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

## Clone Repository

```bash
git clone https://github.com/AshishPatle0043/employee-cloud-api.git
cd employee-cloud-api
```

## Environment Configuration

Copy `.env.example` to `.env` and configure your database credentials.

## Run Using Docker Compose

```bash
docker compose up --build -d
```

## API Documentation

http://localhost:8000/docs

## Health Check

http://localhost:8000/health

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