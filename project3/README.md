# SQL Database Design & Querying
**Author:** Asim Rasheed  
**GitHub:** [Asimrasheed175](https://github.com/Asimrasheed175)  
**Email:** asimrasheed8782@gmail.com  

---

## 📌 About
A production-style relational database project using SQLite covering full schema design, normalization, complex SQL queries, CRUD operations, and database Views.

---

## 🚀 Features
- ✅ 4-table normalized relational schema
- ✅ PRIMARY KEY, FOREIGN KEY, CHECK constraints
- ✅ INNER JOIN, 3-table JOIN queries
- ✅ GROUP BY, HAVING, subqueries
- ✅ Full CRUD operations
- ✅ Reusable database View
- ✅ Foreign key enforcement

---

## 🛠️ Tech Stack
| Tool | Purpose |
|------|---------|
| Python 3 | Script runner |
| SQLite3 | Database engine |
| SQL | Query language |

---

## ▶️ How to Run
```bash
# Clone the repo
git clone https://github.com/Asimrasheed175/sql-database-design.git
cd sql-database-design

# Run (no dependencies needed — uses built-in sqlite3)
python project3_sql_database.py
```

---

## 📁 Project Structure
```
sql-database-design/
│
├── project3_sql_database.py   # Main database script
└── README.md                  # Project documentation
```

---

## 🗃️ Database Schema
```
departments        students
──────────         ──────────────────────
dept_id (PK)  ←── dept_id (FK)
dept_name          student_id (PK)
head               name, email, age, city

courses            enrollments
──────────         ──────────────────────
course_id (PK)     enroll_id (PK)
title         ←──  course_id (FK)
credit_hrs    ←──  student_id (FK)
dept_id (FK)       grade, semester
```

---

## 📊 Sample Output
```
[3] SELECT QUERIES

  3b. Students with Department (INNER JOIN):
     Asim           | Lahore       | Computer Science
     Ali            | Karachi      | Data Science

  3e. Students with Above-Average Courses (Subquery):
     Asim — 3 courses
     Ali  — 3 courses

[5] CREATE & USE VIEW
  Querying the View (filter: grade = A):
     Asim    | Computer Science  | Python Programming  | Fall-2024
```

---

## 🧠 Concepts Used
- Database normalization (1NF–3NF)
- Relational schema design
- SQL DDL (CREATE, ALTER, DROP)
- SQL DML (SELECT, INSERT, UPDATE, DELETE)
- Complex JOINs and subqueries
- Database Views

---

## 📜 License
MIT License — free to use and modify.
