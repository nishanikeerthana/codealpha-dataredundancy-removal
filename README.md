# 🚀 CodeAlpha Task 4 – Data Redundancy Removal System

## 📌 Project Description

The Data Redundancy Removal System is a Python-based application that prevents duplicate records from being stored in a SQLite database. Before inserting a new user record, the program checks whether the email already exists. If a duplicate is found, the record is rejected; otherwise, it is stored successfully.

This project demonstrates how to maintain data integrity and avoid redundant data using Python and SQLite.

---

## ✨ Features

- ✅ Add new user records
- ✅ Detect duplicate email addresses
- ✅ Prevent duplicate data insertion
- ✅ View all stored records
- ✅ Menu-driven console application
- ✅ Uses SQLite database for data storage

---

## 🛠️ Technologies Used

- Python 3
- SQLite3

---

## 📂 Project Structure

```
CodeAlpha_DataRedundancyRemoval/
│── app.py
│── data.db
│── README.md
```

---

## ▶️ How to Run

### Step 1: Clone the repository

```bash
git clone https://github.com/yourusername/codealpha-dataredundancy-removal.git
```

### Step 2: Open the project folder

```bash
cd codealpha-dataredundancy-removal
```

### Step 3: Run the program

```bash
python app.py
```

---

## 📋 Menu Options

```
1. Add New Record
2. View All Records
3. Exit
```

---

## 💾 Database

The application uses **SQLite**.

Database Name:

```
data.db
```

Table Name:

```
users
```

Columns:

- id
- name
- email

---

## 📸 Sample Output

```
=============================================
     DATA REDUNDANCY REMOVAL SYSTEM
=============================================

1. Add New Record
2. View All Records
3. Exit

Enter your choice: 1

Enter Name: Keerthana
Enter Email: nishanikeerthana@gmail.com

✅ Record added successfully!
```

If the email already exists:

```
❌ Duplicate data found!
Record not added.
```

---

## 🎯 Project Objectives

- Prevent duplicate user records.
- Improve database consistency.
- Demonstrate CRUD operations using SQLite.
- Learn database validation in Python.

---

## 👩‍💻 Author

**Nishani Keerthana**

**CodeAlpha Python Programming Internship**

GitHub: https://github.com/nishanikeerthana
