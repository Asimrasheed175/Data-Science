# ============================================================
# PROJECT 3: SQL Database Design & Querying
# Author  : Asim Rasheed
# Email   : asimrasheed8782@gmail.com
# Description: Normalized relational DB using SQLite.
#              Covers CRUD, JOINs, Subqueries, and Views.
# ============================================================

import sqlite3
import os

DB_NAME = "coders_network.db"

# ── Connect ───────────────────────────────────────────────────
def connect():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row   # dict-like rows
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

# ══════════════════════════════════════════════════════════════
# STEP 1 — DDL: Create Tables
# ══════════════════════════════════════════════════════════════
def create_tables(conn):
    print("\n[1] CREATING TABLES")
    conn.executescript("""
        DROP TABLE IF EXISTS enrollments;
        DROP TABLE IF EXISTS courses;
        DROP TABLE IF EXISTS students;
        DROP TABLE IF EXISTS departments;

        -- Departments (parent)
        CREATE TABLE departments (
            dept_id   INTEGER PRIMARY KEY AUTOINCREMENT,
            dept_name TEXT    NOT NULL UNIQUE,
            head      TEXT    NOT NULL
        );

        -- Students
        CREATE TABLE students (
            student_id INTEGER  PRIMARY KEY AUTOINCREMENT,
            name       TEXT     NOT NULL,
            email      TEXT     NOT NULL UNIQUE,
            age        INTEGER  CHECK(age >= 16 AND age <= 60),
            city       TEXT     NOT NULL,
            dept_id    INTEGER  NOT NULL,
            FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
        );

        -- Courses
        CREATE TABLE courses (
            course_id   INTEGER PRIMARY KEY AUTOINCREMENT,
            title       TEXT    NOT NULL,
            credit_hrs  INTEGER NOT NULL CHECK(credit_hrs BETWEEN 1 AND 4),
            dept_id     INTEGER NOT NULL,
            FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
        );

        -- Enrollments (junction table)
        CREATE TABLE enrollments (
            enroll_id  INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            course_id  INTEGER NOT NULL,
            grade      TEXT    CHECK(grade IN ('A','B','C','D','F')),
            semester   TEXT    NOT NULL,
            FOREIGN KEY (student_id) REFERENCES students(student_id),
            FOREIGN KEY (course_id)  REFERENCES courses(course_id),
            UNIQUE(student_id, course_id, semester)
        );
    """)
    print("    ✅ Tables created: departments, students, courses, enrollments")

# ══════════════════════════════════════════════════════════════
# STEP 2 — DML: Insert Data (CREATE)
# ══════════════════════════════════════════════════════════════
def insert_data(conn):
    print("\n[2] INSERTING DATA")

    conn.executemany(
        "INSERT INTO departments (dept_name, head) VALUES (?,?)",
        [
            ("Computer Science", "Dr. Khalid"),
            ("Data Science",     "Dr. Ayesha"),
            ("Software Eng.",    "Dr. Imran"),
        ]
    )

    conn.executemany(
        "INSERT INTO students (name,email,age,city,dept_id) VALUES (?,?,?,?,?)",
        [
            ("Asim Rasheed",  "asimrasheed8782@gmail.com", 21, "Lahore",    1),
            ("Ali Hassan",    "ali@example.com",           22, "Karachi",   2),
            ("Sara Khan",     "sara@example.com",          20, "Islamabad", 1),
            ("Hamza Malik",   "hamza@example.com",         23, "Lahore",    3),
            ("Zara Ahmed",    "zara@example.com",          21, "Karachi",   2),
            ("Bilal Sheikh",  "bilal@example.com",         24, "Islamabad", 3),
        ]
    )

    conn.executemany(
        "INSERT INTO courses (title,credit_hrs,dept_id) VALUES (?,?,?)",
        [
            ("Python Programming",    3, 1),
            ("Data Analysis",         3, 2),
            ("Machine Learning",      4, 2),
            ("Database Systems",      3, 1),
            ("Web Development",       3, 3),
            ("Statistics for DS",     3, 2),
        ]
    )

    conn.executemany(
        "INSERT INTO enrollments (student_id,course_id,grade,semester) VALUES (?,?,?,?)",
        [
            (1, 1, "A", "Fall-2024"),
            (1, 4, "B", "Fall-2024"),
            (1, 2, "A", "Spring-2025"),
            (2, 2, "B", "Fall-2024"),
            (2, 3, "A", "Spring-2025"),
            (2, 6, "B", "Spring-2025"),
            (3, 1, "A", "Fall-2024"),
            (3, 4, "A", "Fall-2024"),
            (4, 5, "B", "Fall-2024"),
            (4, 1, "C", "Spring-2025"),
            (5, 2, "A", "Fall-2024"),
            (5, 3, "B", "Spring-2025"),
            (6, 5, "A", "Fall-2024"),
            (6, 4, "B", "Spring-2025"),
        ]
    )
    conn.commit()
    print("    ✅ Sample data inserted.")

# ══════════════════════════════════════════════════════════════
# STEP 3 — READ: SELECT Queries
# ══════════════════════════════════════════════════════════════
def run_select_queries(conn):
    print("\n[3] SELECT QUERIES")

    # 3a — All students
    print("\n  3a. All Students:")
    rows = conn.execute(
        "SELECT student_id, name, city, dept_id FROM students ORDER BY name"
    ).fetchall()
    for r in rows:
        print(f"     [{r['student_id']}] {r['name']} | {r['city']}")

    # 3b — INNER JOIN: students with their department
    print("\n  3b. Students with Department (INNER JOIN):")
    rows = conn.execute("""
        SELECT s.name, s.city, d.dept_name
        FROM   students s
        JOIN   departments d ON s.dept_id = d.dept_id
        ORDER  BY d.dept_name, s.name
    """).fetchall()
    for r in rows:
        print(f"     {r['name']:<15} | {r['city']:<12} | {r['dept_name']}")

    # 3c — 3-table JOIN: enrollments with student & course names
    print("\n  3c. Enrollment Details (3-table JOIN):")
    rows = conn.execute("""
        SELECT s.name  AS student,
               c.title AS course,
               e.grade,
               e.semester
        FROM   enrollments e
        JOIN   students s ON e.student_id = s.student_id
        JOIN   courses  c ON e.course_id  = c.course_id
        ORDER  BY e.semester, s.name
    """).fetchall()
    for r in rows:
        print(f"     {r['student']:<15} | {r['course']:<25} | Grade: {r['grade']} | {r['semester']}")

    # 3d — GROUP BY: course enrollment count
    print("\n  3d. Enrollment Count per Course (GROUP BY):")
    rows = conn.execute("""
        SELECT c.title, COUNT(e.enroll_id) AS enrolled
        FROM   courses c
        LEFT JOIN enrollments e ON c.course_id = e.course_id
        GROUP  BY c.title
        ORDER  BY enrolled DESC
    """).fetchall()
    for r in rows:
        print(f"     {r['title']:<30} → {r['enrolled']} students")

    # 3e — Subquery: students with above-average enrollments
    print("\n  3e. Students with Above-Average Courses (Subquery):")
    rows = conn.execute("""
        SELECT s.name, COUNT(e.course_id) AS courses
        FROM   students s
        JOIN   enrollments e ON s.student_id = e.student_id
        GROUP  BY s.student_id
        HAVING COUNT(e.course_id) > (
            SELECT AVG(cnt)
            FROM (
                SELECT COUNT(course_id) AS cnt
                FROM   enrollments
                GROUP  BY student_id
            )
        )
    """).fetchall()
    for r in rows:
        print(f"     {r['name']} — {r['courses']} courses")

# ══════════════════════════════════════════════════════════════
# STEP 4 — UPDATE & DELETE (CRUD)
# ══════════════════════════════════════════════════════════════
def crud_operations(conn):
    print("\n[4] UPDATE & DELETE")

    # Update a grade
    conn.execute("""
        UPDATE enrollments SET grade = 'A'
        WHERE student_id = 4 AND course_id = 1
    """)
    conn.commit()
    print("    ✅ Updated Hamza's grade in Python Programming → A")

    # Delete an enrollment
    conn.execute("""
        DELETE FROM enrollments
        WHERE student_id = 6 AND course_id = 4
    """)
    conn.commit()
    print("    ✅ Deleted Bilal's enrollment in Database Systems")

# ══════════════════════════════════════════════════════════════
# STEP 5 — VIEW
# ══════════════════════════════════════════════════════════════
def create_and_use_view(conn):
    print("\n[5] CREATE & USE VIEW")

    conn.executescript("""
        DROP VIEW IF EXISTS student_report;
        CREATE VIEW student_report AS
            SELECT s.name        AS student,
                   d.dept_name   AS department,
                   c.title       AS course,
                   e.grade,
                   e.semester
            FROM   enrollments e
            JOIN   students    s ON e.student_id = s.student_id
            JOIN   departments d ON s.dept_id    = d.dept_id
            JOIN   courses     c ON e.course_id  = c.course_id;
    """)
    print("    ✅ View 'student_report' created.")

    print("\n  Querying the View (filter: grade = A):")
    rows = conn.execute(
        "SELECT * FROM student_report WHERE grade = 'A' ORDER BY student"
    ).fetchall()
    for r in rows:
        print(f"     {r['student']:<15} | {r['department']:<18} | {r['course']:<25} | {r['semester']}")

# ── Cleanup ───────────────────────────────────────────────────
def cleanup():
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)

# ── Main ──────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 60)
    print("   SQL DATABASE DESIGN & QUERYING — Asim Rasheed")
    print("=" * 60)

    cleanup()                        # fresh start
    conn = connect()

    create_tables(conn)
    insert_data(conn)
    run_select_queries(conn)
    crud_operations(conn)
    create_and_use_view(conn)

    conn.close()
    cleanup()

    print(f"\n{'='*60}")
    print("  All SQL operations completed successfully! ✅")
    print("=" * 60)
