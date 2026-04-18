# Todo + Projects API

Simple FastAPI task/project management API with JWT auth, soft delete, and background task reminder.

## Install and Run

1. Create and activate virtualenv:
```bash
python -m venv .venv
.\.venv\Scripts\activate
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Start the app:
```bash
uvicorn app.main:app --reload
```
4. Open API docs:
- http://127.0.0.1:8000/docs

### Optional: Docker (bonus)
Build and run with Docker:
```bash
docker compose up --build
```
Open http://127.0.0.1:8000/docs

Stop:
```bash
docker compose down
```

## Run Tests

```bash
set PYTHONPATH=. & python -m pytest -q
```

## Endpoints Overview

### Authentication
- `POST /auth/register` (body: `{email, password}`)
- `POST /auth/login` (form data: `username`, `password`) returns `access_token`

### Projects (authenticated)
- `POST /projects/` create project
- `GET /projects/` list current user projects
- `PUT /projects/{project_id}` update project
- `DELETE /projects/{project_id}` soft delete project

### Tasks (authenticated)
- `POST /tasks/` create task (fields: title, description, status, due_date, priority, project_id)
- `GET /tasks/?project_id=<id>` list tasks (optional project filter)
- `PUT /tasks/{task_id}` update own task
- `DELETE /tasks/{task_id}` soft delete own task
- `POST /tasks/{task_id}/complete` mark as done

### Notes
- Use `Authorization: Bearer <token>` for all protected routes.
- Soft delete uses `is_deleted` flags.
- Background task prints due-soon reminder when due_date is tomorrow.


## 👤 Author

Muhammad Asad  
Python AI Engineer  

- GitHub: https://github.com/your-username  
- Email: your.email@example.com  
- LinkedIn: https://www.linkedin.com/in/your-profile  