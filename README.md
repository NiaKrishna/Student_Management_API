# Student Management API

My cloud computing internship project. It is a Python API (FastAPI + SQLite) to manage students and classes. I tested all operations in Postman and deployed it to Azure using GitHub Actions.

## Operations

1. Add student details
2. Update student details
3. Delete student details
4. Add class information
5. Update class information
6. Delete class information
7. Register a student to a class
8. Get the list of students in a class

## Endpoints

| Operation | Method | URL |
|---|---|---|
| Add student | POST | /students/ |
| Update student | PUT | /students/{student_id} |
| Delete student | DELETE | /students/{student_id} |
| Add class | POST | /classes/ |
| Update class | PUT | /classes/{class_id} |
| Delete class | DELETE | /classes/{class_id} |
| Register student | POST | /register/ |
| Students in a class | GET | /classes/{class_id}/students/ |

## Run it locally

```
git clone https://github.com/NiaKrishna/Student_Management_API.git
cd Student_Management_API
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs to try the API.

## Deployment

Deployed on Azure App Service. The GitHub Actions workflow deploys it every time I push to main.

Live link: https://studentapi-nia-azdce4fgbsarhffm.centralindia-01.azurewebsites.net/docs

## Postman screenshots

Add student
<img src="screenshots/CREATE%20STUDENT_DETAILS.png" width="500">

Update student
<img src="screenshots/UPDATE%20STUDENT_DETAILS.png" width="500">

Delete student
<img src="screenshots/DELETE%20STUDENT_DETAILS.png" width="500">

Add class
<img src="screenshots/CREATE%20CLASS_INFO.png" width="500">

Update class
<img src="screenshots/UPDATE%20CLASS_INFO.png" width="500">

Delete class
<img src="screenshots/DELETE%20CLASS_INFO.png" width="500">

Register student to class
<img src="screenshots/REGISTER%20STUDENT%20TO%20CLASS.png" width="500">

Students in a class
<img src="screenshots/GET%20STUDENT_LIST.png" width="500">
