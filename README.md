# Employee Cloud API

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

## Clone Repository

```bash
git clone https://github.com/AshishPatle0043/employee-cloud-api.git
cd employee-cloud-api
```

## Run Using Docker

```bash
docker build -t employee-cloud-api .
docker run -d -p 8000:8000 --name employee-api employee-cloud-api
```

## API Documentation

http://localhost:8000/docs

## Health Check

http://localhost:8000/health

## Project Objective

To gain practical experience in backend development, cloud computing, containerization, CI/CD, and DevOps practices.

## Author

Ashish Patle
