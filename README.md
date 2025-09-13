
# FastAPI + MongoDB Employee Assessment API

A robust RESTful API built with **FastAPI** and **MongoDB** for managing employees. Designed to demonstrate backend proficiency, including CRUD, advanced queries, aggregation, authentication, and local environment setup.

***

## Features

- Full CRUD support for **employee records**
- Query, search, and aggregation endpoints
- **MongoDB** as persistent storage (`assessment_db`, `employees`)
- Local setup using Python \& MongoDB
- JWT authentication protecting create, update, and delete actions
- Auto-generated interactive API docs via Swagger (OpenAPI)
***

## Getting Started

### Prerequisites

- Python 3.8+
- MongoDB (running locally)
- Recommended: Virtual environment (`venv`)
- Install dependencies:

```bash
pip install -r requirements.txt
```


### Database

- **Database:** `assessment_db`
- **Collection:** `employees`
- **Sample Employee Document:**

```json
{
  "employee_id": "E123",
  "name": "John Doe",
  "department": "Engineering",
  "salary": 75000,
  "joining_date": "2023-01-15",
  "skills": ["Python", "MongoDB", "APIs"]
}
```


***

## Running Locally

1. Ensure MongoDB is running on your machine at the default port (`localhost:27017`).
2. Start the FastAPI server:

```bash
uvicorn main:app --reload
```

3. Visit `http://localhost:8000/docs` for interactive API documentation.

***

## Project Structure

```
FASTAPI/
│-- config/
│   └── db.py               # Database connection (MongoDB URI/config)
│-- models/
│   ├── auth.py             # Auth models & JWT management
│   └── employee.py         # Employee schema/model definitions
│-- routes/                 # API endpoint routes (CRUD/search/query)
│-- utils/
│   └── auth_utils.py       # Helper functions for authentication
│-- main.py                 # Entrypoint: app startup & router registration
│-- requirements.txt        # List of Python dependencies
```

Each module is separated for clarity and maintainability. Configuration, route logic, models, and utility functions are isolated, making it easier to understand and extend.

***

## API Endpoints

### Core CRUD

| Action | Method | Endpoint | Auth? | Description |
| :-- | :-- | :-- | :-- | :-- |
| Create | POST | `/employees` | Yes | Insert new employee, unique `employee_id` |
| Retrieve | GET | `/employees/{employee_id}` | No | Get employee by `employee_id`, 404 if not found |
| Update | PUT | `/employees/{employee_id}` | Yes | Update employee, allow partial update |
| Delete | DELETE | `/employees/{employee_id}` | Yes | Delete employee, return success/fail message |

### Query \& Aggregation

| Feature | Endpoint | Query Parameter | Description |
| :-- | :-- | :-- | :-- |
| List by Department | `/employees?department=Engineering` | `department` | Sorted by `joining_date` descending |
| Average Salary | `/employees/avg-salary` | - | Aggregate avg salary, group by dept |
| Search by Skill | `/employees/search?skill=Python` | `skill` | List employees with given skill |


***

## Authentication

Three routes (**create**, **update**, **delete**) are **protected**. Use JWT authentication:

- In the Swagger docs (`/docs`), click the **lock icon** to authenticate via JWT before using protected routes.
- You will not be able to perform these operations unless authorized.


