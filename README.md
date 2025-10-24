# Student Management System

A simple **full-stack Student Management System** built with **Python Django (Backend)** and **React.js (Frontend)**.  
This project demonstrates **CRUD operations**, **API integration**, **form validation**, **status color coding**, and **search functionality**.

---

## 🗂 Folder Structure

student-management/
│
├─ backend/ (Django)
│ ├─ manage.py
│ ├─ backend/ (settings, urls)
│ ├─ students/ (app)
│ │ ├─ models.py
│ │ ├─ views.py
│ │ ├─ serializers.py
│ │ └─ urls.py
│ └─ requirements.txt
│
├─ frontend/ (React)
│ ├─ src/
│ │ ├─ components/
│ │ │ ├─ StudentDashboard.js
│ │ │ └─ StudentForm.js
│ │ ├─ pages/
│ │ │ └─ App.js
│ │ ├─ index.js
│ │ └─ styles.css
│ └─ package.json
│
└─ README.md


---

## ⚡ Features

- Add, Edit, Delete students  
- Form validation:
  - Required fields
  - Marks (0–100)
  - Valid email
- Status highlighting:
  - Enrolled → Green
  - Completed → Blue
  - Dropped → Red
- Search students by name or email  
- Toast notifications for success/error actions  
- Modular React components & clean structure  

---

## 🔧 Prerequisites

- Python 3.x  
- Node.js & npm  
- PostgreSQL or default Django SQLite  

---

## 🚀 Backend Setup (Django)

1. Navigate to backend folder:

```bash
cd backend


Create virtual environment:

python -m venv env


Activate environment:

Windows:

env\Scripts\activate


Mac/Linux:

source env/bin/activate


Install dependencies:

pip install -r requirements.txt


Apply migrations:

python manage.py migrate


Run server:

python manage.py runserver


Backend will run on: http://127.0.0.1:8000/

⚛ Frontend Setup (React)

Navigate to frontend folder:

cd frontend


Install dependencies:

npm install


Start React app:

npm start


Frontend will run on: http://localhost:3000/

Make sure backend is running before using the app.

🎯 Usage

Open frontend in browser

Add a new student via form

Edit existing student by clicking Edit

Delete a student by clicking Delete

Search students using the search bar

Status will be color-coded and notifications will appear on success/error

📌 Notes

The API URL is set to http://127.0.0.1:8000/api/students/ in React. Update if your backend URL changes.

Toast notifications handled by react-toastify.

Form validation is done before submitting data to backend.



💻 Author

Name: Drisya S.

GitHub: https://github.com/Drisyaa438

Email: drisyaa@yahoo.com
