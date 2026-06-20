# 🎓 CampusConnect - Placement Management System

## 📌 Project Overview

CampusConnect is a web-based Placement Management System developed using Python, Flask, SQLite, HTML, CSS, and Bootstrap.

The system helps colleges manage placement activities efficiently by providing separate portals for Students, Admins, and Super Admins.

Students can view companies, apply for jobs based on eligibility criteria, and track their application status. Administrators can manage companies, applications, and student records through an interactive dashboard.

---

## 🚀 Features

### 👨‍🎓 Student Module

* Student Registration
* Student Login & Logout
* View Available Companies
* Apply for Companies
* CGPA Eligibility Verification
* Track Application Status

  * Pending
  * Selected
  * Rejected
* Dashboard with Statistics

### 👨‍💼 Admin Module

* Admin Login & Logout
* Dashboard Analytics
* Search Students
* Add Companies
* Edit Companies
* Delete Companies
* View Applications
* Update Application Status

### 👑 Super Admin Module

* Add New Admins
* View Admins
* Delete Admins
* Role-Based Access Control

---

## 🛠️ Tech Stack

### Backend

* Python
* Flask

### Database

* SQLite

### Frontend

* HTML
* CSS
* Bootstrap 5

### Tools

* Git
* GitHub
* VS Code

---

## 🗄️ Database Tables

### Students

* id
* name
* email
* branch
* cgpa
* password

### Admins

* id
* username
* password
* role

### Companies

* id
* company_name
* role
* package
* cgpa_required

### Applications

* id
* student_id
* company_id
* status

---

## 🔐 Key Functionalities

* Role-Based Authentication
* Eligibility Checking Using CGPA
* Application Status Management
* Dashboard Analytics
* Duplicate Application Prevention
* Secure Session Management

---

## 📸 Screenshots

Add screenshots of:

1. Home Page
2. Student Dashboard
3. Admin Dashboard
4. Companies Page
5. Applications Page

---

## ▶️ How to Run

1. Clone the repository

```bash
git clone <repository-url>
```

2. Move into project folder

```bash
cd CampusConnect-Placement-Management-System
```

3. Create Database

```bash
python database.py
```

4. Run Application

```bash
python app.py
```

5. Open Browser

```text
http://127.0.0.1:5000
```

---

## 📈 Future Enhancements

* Resume Upload
* Email Notifications
* Placement Reports
* Interview Scheduling
* Company Search Filters

---

## 👨‍💻 Developed By

**Manukonda Sridhar**

B.Tech - Computer Science & Engineering

Raghu Engineering College
