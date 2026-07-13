# Student Management System

A Python and MySQL based console application for managing student records.

## Features

- Add Student
- View Students
- Search Student
- Update Student
- Delete Student

## Technologies Used

- Python
- MySQL
- mysql-connector-python

## Project Structure

Student-Management-System/
├── database/
│ └── student_db.sql
│
├── config.py
├── database_connection.py
├── main.py
├── student.py
├── requirements.txt
└── README.md

## Database

MySQL database is used for storing student information.

Database table:

- students

Columns:

- roll_no (Primary Key)
- name
- age
- course


## How to Run

### 1. Clone Repository


git clone https://github.com/induyadav3352/Student-Management-System.git


### 2. Install Dependencies


pip install -r requirements.txt


### 3. Configure MySQL Database

Create database:


student_db


Create table using:


database/student_db.sql


Configure MySQL credentials in `.env` file.


### 4. Run Application


python main.py



## CRUD Operations Implemented

- Create → Add Student
- Read → View/Search Student
- Update → Update Student Details
- Delete → Remove Student Record
