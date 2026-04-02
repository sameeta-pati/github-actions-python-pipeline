# Python CI/CD Pipeline with GitHub Actions

This project is a simple Task Management REST API built using Python and Flask. It demonstrates CI/CD practices using GitHub Actions, including automated testing, linting, and Docker image build workflows.

## Features

- Flask-based REST API
- Full CRUD operations for tasks
- Automated testing with pytest
- Linting with flake8
- CI pipeline with GitHub Actions
- Docker support

## API Endpoints

### Health Check
- `GET /`
- Returns API status message

### Get All Tasks
- `GET /tasks`

### Get Single Task
- `GET /tasks/<id>`

### Add New Task
- `POST /tasks`

Example request body:

```json
{
  "title": "Learn GitHub Actions"
}