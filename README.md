# Student Management API

A backend REST API for managing student records, built with FastAPI, Pydantic, PostgreSQL and Docker. The project starts with a simple in-memory version that loads student data from a JSON file. It is then rebuilt on a PostgreSQL database using SQLAlchemy, so records are stored permanently.

## About the Project

The API lets a client create, view, update and delete students, and look through the records with filtering, sorting and pagination. Every request is checked by Pydantic before it reaches the database, so invalid data such as a bad email or an out-of-range value is rejected with a clear error message.

The project was built in stages to show how a real API grows:

1. **API basics:** routes, HTTP methods, status codes, and path and query parameters.
2. **Data validation:** Pydantic models with type hints, field constraints, email validation and custom validators.
3. **CRUD operations:** create, read, update and delete routes, with partial updates supported.
4. **Database integration:** PostgreSQL with SQLAlchemy models, session management and separate input and output schemas.
5. **Packaging:** Docker and Docker Compose, so the app runs the same way on any machine, and deployment on Render.

## Features

- **Full CRUD:** add, fetch, update and delete student records
- **Partial updates:** change only the fields that are sent, without overwriting the rest
- **Filtering:** narrow down the list of students with query parameters
- **Sorting:** order results by a chosen field, ascending or descending
- **Pagination:** fetch records in pages using offset and limit
- **Validation:** field constraints (minimum and maximum values, minimum length), `EmailStr` for emails, and custom `@field_validator` rules
- **Computed fields:** a student's grade is calculated automatically from other values with `@computed_field`
- **Clean responses:** `response_model` shapes the output so only the intended fields are returned
- **Error handling:** correct HTTP status codes and `HTTPException` messages, such as 404 when a student is not found
- **Dependency injection:** database sessions are handled with a `get_db` dependency
- **CORS support:** a simple HTML/CSS or Streamlit frontend can call the API
- **Auto-generated docs:** interactive Swagger UI at `/docs`
- **Containerized:** Docker and Docker Compose configuration

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/students` | List students, with filters, sorting and pagination |
| GET | `/students/{id}` | Get a single student |
| POST | `/create-student` | Create a new student |
| PUT | `/update-student/{id}` | Update a student, with partial updates |
| DELETE | `/delete-student/{id}` | Delete a student |

```
### Query Parameters for Listing

| Parameter | Purpose |
| --- | --- |
| `sort_by` | Field to sort the results by |
| `order` | `asc` or `desc` |
| `offset` | Number of records to skip |
| `limit` | Maximum number of records to return |
```
## Tech Stack

| Area | Tool |
| --- | --- |
| Framework | FastAPI |
| Validation | Pydantic |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Server | Uvicorn |
| Containers | Docker, Docker Compose |
| Hosting | Render |

## What I Learned

- How client-server communication works, and how REST APIs are designed
- Building and testing endpoints with FastAPI and its Swagger UI
- Validating and shaping data with Pydantic models and schemas
- Connecting an API to PostgreSQL with SQLAlchemy and dependency injection
- Containerizing an application with Docker and deploying it to the cloud

```
## Acknowledgements

Built while following the FastAPI course by Tanishq Vyas on the Sheryians AI School YouTube channel.
```
