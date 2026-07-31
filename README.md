# 🎓 Student Management System API

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge\&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-009688?style=for-the-badge\&logo=fastapi)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-red?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge\&logo=sqlite)
![Swagger](https://img.shields.io/badge/Swagger-UI-success?style=for-the-badge\&logo=swagger)

</p>

---

## 📌 Project Overview

The **Student Management System API** is a RESTful API built using **FastAPI** and **SQLAlchemy**. It provides complete **CRUD (Create, Read, Update, Delete)** functionality for managing student records in a database.

The API includes automatic interactive documentation using **Swagger UI**, making it easy to test endpoints directly from the browser.

---

# ✨ Features

✅ Create Student

✅ Get All Students

✅ Get Student by ID

✅ Update Student Details

✅ Delete Student by ID

✅ Delete All Students

✅ Email Duplicate Validation

✅ Automatic Swagger Documentation

---

# 🛠️ Tech Stack

| Technology     | Purpose              |
| -------------- | -------------------- |
| 🐍 Python      | Programming Language |
| ⚡ FastAPI      | REST API Framework   |
| 🗄️ SQLAlchemy | ORM                  |
| 💾 SQLite      | Database             |
| 📄 Pydantic    | Data Validation      |
| 🚀 Uvicorn     | ASGI Server          |

---

# 📁 Project Structure

```text
student_management_system/
│
├── main.py
├── models.py
├── schemas.py
├── database.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/student-management-system.git
```

---

### 2️⃣ Move into Project

```bash
cd student-management-system
```

---

### 3️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

---

### 4️⃣ Activate Environment

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

---

### 5️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 6️⃣ Run the API

```bash
uvicorn main:app --reload
```

---

# 🌐 API URLs

| Service    | URL                         |
| ---------- | --------------------------- |
| Home       | http://127.0.0.1:8000/      |
| Swagger UI | http://127.0.0.1:8000/docs  |
| ReDoc      | http://127.0.0.1:8000/redoc |

---

# 📚 API Endpoints

## 🟢 Create Student

```http
POST /students/
```

### Request Body

```json
{
  "name": "John",
  "age": 21,
  "course": "Computer Science",
  "email": "john@example.com"
}
```

---

## 🔵 Get All Students

```http
GET /students
```

---

## 🟣 Get Student by ID

```http
GET /students/{student_id}
```

Example

```http
GET /students/1
```

---

## 🟠 Update Student

```http
PUT /students/{student_id}
```

---

## 🔴 Delete Student

```http
DELETE /students/{student_id}
```

---

## ⚫ Delete All Students

```http
DELETE /students/delete/all
```

---

# 📄 Sample Response

```json
{
    "id": 1,
    "name": "John",
    "age": 21,
    "course": "Computer Science",
    "email": "john@example.com"
}
```

---

# ❌ Error Response

```json
{
    "detail": "Student not found"
}
```

---

# 🔄 CRUD Operations

| Operation           | Method |
| ------------------- | ------ |
| Create Student      | POST   |
| Read All Students   | GET    |
| Read Student by ID  | GET    |
| Update Student      | PUT    |
| Delete Student      | DELETE |
| Delete All Students | DELETE |

---

# 🖼️ API Flow

```text
Client
   │
   ▼
FastAPI
   │
   ▼
SQLAlchemy ORM
   │
   ▼
SQLite Database
```

---

# 🧪 Testing

The API can be tested using:

* ✅ Swagger UI
* ✅ ReDoc
* ✅ Postman
* ✅ Thunder Client
* ✅ cURL

---

# 📌 Future Improvements

* 🔐 JWT Authentication
* 👤 User Login & Registration
* 🔍 Search Students
* 📄 Pagination
* 📤 Export Student Data (PDF/Excel)
* 📧 Email Notifications

---

# 👨‍💻 Author

**Jonnadula Naga Samba Siva Rao**

Python Developer | FastAPI Developer | Backend Developer

---

# ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub!

---

<p align="center">

**🚀 Built with ❤️ using FastAPI & SQLAlchemy**

</p>
