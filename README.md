# 🎓 CampusConnect - Placement Management System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple?logo=bootstrap)
![License](https://img.shields.io/badge/License-Educational-green)

### A Web-Based Placement Management System for Colleges

Manage students, companies, placement drives, job applications, and recruitment activities through a centralized platform.

🌐 **Live Demo:** https://campusconnect-placement-management-system.onrender.com

</div>

---

# 📌 Project Overview

CampusConnect is a web-based **Placement Management System** developed using **Python, Flask, SQLite, HTML, CSS, Bootstrap, and JavaScript**.

The system simplifies campus recruitment by providing dedicated portals for **Students, Admins, and Super Admins**. Students can explore placement opportunities, apply for eligible companies, and track their application status, while administrators can efficiently manage placement drives, student records, and recruitment processes.

---

# 🚀 Live Demo

### 🌍 Website

https://campusconnect-placement-management-system.onrender.com

---

# ✨ Features

## 👨‍🎓 Student Module

- Student Registration & Login
- Secure Authentication
- View Available Companies
- Apply for Jobs
- CGPA Eligibility Verification
- Track Application Status
- Student Dashboard

---

## 👨‍💼 Admin Module

- Admin Login
- Dashboard Analytics
- Manage Companies
- View Student Applications
- Update Application Status
- Search Students
- Delete Companies

---

## 👑 Super Admin Module

- Add New Admins
- View Admin List
- Delete Admins
- Role-Based Access Control

---

## 📊 Dashboard

- Total Students
- Total Companies
- Total Applications
- Placement Statistics
- Recruitment Overview

---

## 🔐 Security Features

- Role-Based Authentication
- Session Management
- Duplicate Application Prevention
- Eligibility Verification
- Secure Login System

---

# 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python |
| Backend | Flask |
| Database | SQLite |
| Frontend | HTML5, CSS3, Bootstrap 5, JavaScript |
| Version Control | Git, GitHub |
| IDE | VS Code |
| Deployment | Render |

---

# 🗄️ Database Design

### Students

- ID
- Name
- Email
- Branch
- CGPA
- Password

### Admins

- ID
- Username
- Password
- Role

### Companies

- Company Name
- Job Role
- Package
- Required CGPA

### Applications

- Student ID
- Company ID
- Application Status

---

# 🏗️ System Architecture

```text
                 Student/Admin

                       │

                       ▼

            Flask Web Application

         ┌─────────────┴─────────────┐

         ▼                           ▼

     SQLite Database          Authentication

         │                           │

         └─────────────┬─────────────┘

                       ▼

             Placement Management

        Students | Companies | Applications
```

---

# 📁 Project Structure

```text
CampusConnect/

│── app.py
│── placement.db
│── requirements.txt
│── runtime.txt

├── static/
│   ├── css/
│   ├── js/
│   └── images/

├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── companies.html
│   ├── applications.html
│   ├── admin_dashboard.html
│   └── ...
```

---

# 📸 Screenshots

Add screenshots of:

- 🏠 Home Page
- 👨‍🎓 Student Dashboard
- 👨‍💼 Admin Dashboard
- 🏢 Companies Page
- 📄 Applications Page
- 📊 Placement Dashboard

---

# ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/Sridhar-manukonda23/CampusConnect-Placement-Management-System.git
```

### Navigate to Project

```bash
cd CampusConnect-Placement-Management-System
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

---

# 🎯 Future Enhancements

- Resume Upload
- Email Notifications
- Interview Scheduling
- Company Search Filters
- Placement Reports
- Student Profile Management
- Multi-College Support
- Cloud Database Integration

---

# 👨‍💻 Developer

## Manukonda Sridhar

**B.Tech - Computer Science & Engineering**

📍 Raghu Engineering College

### Connect with Me

- 🔗 GitHub: https://github.com/Sridhar-manukonda23
- 💼 LinkedIn: https://www.linkedin.com/in/manukonda-sridhar-9b04263a7/

---

# 📜 License

This project is developed for educational purposes.

It demonstrates the implementation of a real-world Placement Management System using Python and Flask.

---

<div align="center">

### ⭐ If you found this project helpful, please consider giving it a Star!

Made with ❤️ by **Manukonda Sridhar**

</div>
