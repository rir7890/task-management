# 📝 Task Manager (Clean Architecture with Repository Pattern)

A structured Task Manager project built using Python, demonstrating
clean architecture principles and design patterns such as Repository
Pattern and Dependency Injection.

This project separates business logic from data access logic and
supports multiple storage mechanisms (JSONL file & SQLite database).

---

## 🚀 Features

- Create, update, delete, and validate tasks
- File-based storage using JSONL
- Database storage using SQLite
- Repository Pattern implementation
- Service Layer abstraction
- Dependency Injection
- Logging support
- Clean and modular architecture

---

## 🏗️ Architecture

The project follows a layered architecture:

Service Layer\
↓\
Repository Interface (Abstract / Protocol)\
↓\
Concrete Implementation (JSONL / SQLite)\
↓\
Data Storage

### Classes & Objects Used

- Class definition
- Instance variables and methods
- `__init__` constructor
- `self` keyword

---

### Context Managers & File Operations Used

- Context managers (`with` statement)
- File I/O best practices
- Custom context managers
- Resource management
- Enumerations for constants

---

### Advanced OOP

- Dataclasses (modern Python)
- Inheritance
- Method overriding

---

### Design Patterns Used

- Repository Pattern
- Dependency Injection
- Service Layer Pattern
- Abstract Base Classes (ABC)
- Protocol Interfaces

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

git clone https://github.com/rir7890/task-management.git
cd task-management

### 2️⃣ Create Virtual Environment

python -m venv venv

Activate it:

Git Bash / Mac / Linux\
source venv/bin/activate

Windows CMD\
venv`\Scripts`{=tex}`\activate`{=tex}

PowerShell\
venv`\Scripts`{=tex}`\Activate`{=tex}.ps1

### 3️⃣ Install Dependencies

pip install -r requirements.txt

---

## ▶️ Running the Project

python main.py

---

## 🧠 Example Usage

from repositories.jsonl_repository import JsonlRepository\
from services.sqlite_services import SqliteServices

repo = JsonlRepository()\
service = SqliteServices(repo)

task = { "title": "Learn Design Patterns", "description": "Practice
repository pattern implementation" }

service.create_task(task)

---

## 📋 Logging

The project uses a centralized logging system for:

- Errors
- Warnings
- Info messages

---

## 🎯 Learning Goals

This project demonstrates:

- Clean code practices
- Layered architecture
- Separation of concerns
- Scalable backend structure
- Interface-driven development

---

## 👨‍💻 Author

Rahul Kumar\
Computer Science Engineer\
Passionate about backend architecture and system design.

---

⭐ If you like this project, consider giving it a star on GitHub!
