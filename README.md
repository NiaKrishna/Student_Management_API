# Student Management API

A REST API built with **FastAPI**, **SQLAlchemy** and **SQLite** for managing students and classes.
It is deployed to **Azure App Service** using **GitHub Actions**, and every operation was tested with **Postman**.

## Features

| # | Operation | Method & endpoint |
|---|-----------|-------------------|
| 1 | Create student | `POST /students/` |
| 2 | Update student | `PUT /students/{student_id}` |
| 3 | Delete student | `DELETE /students/{student_id}` |
| 4 | Create class | `POST /classes/` |
| 5 | Update class | `PUT /classes/{class_id}` |
| 6 | Delete class | `DELETE /classes/{class_id}` |
| 7 | Register student to a class | `POST /register/` |
| 8 | List students in a class | `GET /classes/{class_id}/students/` |

Extra helpers: `GET /students/` and `GET /classes/` list everything. Interactive docs are at `/docs`.

### Request bodies

**Student**
```json
{ "first_name": "Nia", "middle_name": "V", "last_name": "Krishna", "age": 20, "city": "Kochi" }
```
**Class**
```json
{ "class_name": "Python Basics", "description": "Intro course", "start_date": "2025-07-01", "end_date": "2025-07-31", "number_of_hours": 40 }
```
**Register**
```json
{ "student_id": 1, "class_name": "Python Basics" }
```

### Error handling
- `404` if a student or class does not exist
- `400` if a class name already exists
- `409` if a student is already registered for that class

## Run locally

```bash
git clone <your-repo-url>
cd Student_Management_API
python -m venv venv
venv\Scripts\activate          # Windows   (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
uvicorn main:app --reload
```
Open http://127.0.0.1:8000/docs

## Deployment (Azure + GitHub Actions)

The workflow in `.github/workflows/azure-webapps-python.yml` builds and deploys on every push to `main`.
It needs the `AZURE_WEBAPP_PUBLISH_PROFILE` repository secret, and the Web App's startup command is:

```
gunicorn -k uvicorn.workers.UvicornWorker main:app
```

> Note: the app uses a SQLite file, which is fine for a demo but may reset when the app is redeployed.
> For production use, set the `DATABASE_URL` environment variable to a managed database (Azure SQL / PostgreSQL).

Live URL: `https://<your-app-name>.azurewebsites.net/docs`

## Postman screenshots

| Operation | Screenshot |
|-----------|------------|
| Create student | <img src="screenshots/CREATE%20STUDENT_DETAILS.png" width="420"> |
| Update student | <img src="screenshots/UPDATE%20STUDENT_DETAILS.png" width="420"> |
| Delete student | <img src="screenshots/DELETE%20STUDENT_DETAILS.png" width="420"> |
| Create class | <img src="screenshots/CREATE%20CLASS_INFO.png" width="420"> |
| Update class | <img src="screenshots/UPDATE%20CLASS_INFO.png" width="420"> |
| Delete class | <img src="screenshots/DELETE%20CLASS_INFO.png" width="420"> |
| Register student to class | <img src="screenshots/REGISTER%20STUDENT%20TO%20CLASS.png" width="420"> |
| List students in a class | <img src="screenshots/GET%20STUDENT_LIST.png" width="420"> |
