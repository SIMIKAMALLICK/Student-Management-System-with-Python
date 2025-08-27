# Student Management System (Streamlit + JSON)

This project is a **Student Management System** built using **Python** and **Streamlit**.  
It allows you to manage student records (Add, View, Search, Delete) through a simple web-based interface.  
All student data is stored in a JSON file (students.json) so that it persists even after restarting the app.

---
## Project Purpose
The main purpose of this project is to demonstrate:
- Transitioning from a **console-based Python program** to a **web-based application** using Streamlit.
- Basic **CRUD operations** (Create, Read, Update, Delete).
- Simple **file-based data persistence** using JSON instead of a database.

---

## Features
- **Add Student** - Enter Roll Number, Name, and Degree.
- **View Students** - Display all stored student records.
- **Search Student** - Find a student by Roll Number.
- **Delete Student** - Remove a student record by Roll Number.
- **Data Persistence** - Records are saved in students.json.

---

## How Data Storage Works
1. **Loading Data**
   - At app startup, the program checks if students.json exists.
   - If yes → loads the file into a Python list.
   - If no → starts with an empty list.

2. **Saving Data**
   - Whenever a student is added or deleted, the updated list is written back into students.json.

## Demo:
---

### Adding the student details:
<img width="1919" height="1079" alt="image" src="https://github.com/user-attachments/assets/4462c588-942a-4a01-976a-c9ac5dda5a00" />

### View the student records:
<img width="1919" height="1079" alt="image" src="https://github.com/user-attachments/assets/e5c4e6f7-6a36-414a-b836-4c03d25da4d8" />

### Search for any student details:
<img width="1919" height="1079" alt="image" src="https://github.com/user-attachments/assets/47912f88-0424-44b1-b9f5-e4952b7e7fff" />

### Delete any student record:
<img width="1919" height="1079" alt="image" src="https://github.com/user-attachments/assets/b948c607-df5e-40de-8740-46b564dd7a34" />

### Leave the operation:
<img width="1919" height="1079" alt="image" src="https://github.com/user-attachments/assets/d9f0d9c1-af32-4e44-936a-3c755849b9c5" />




