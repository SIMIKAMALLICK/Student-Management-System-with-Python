#os.path.exists(FILE) → checks if students.json already exists in the current folder.
#with open(FILE, "r") as f: → opens the file in read mode.
#json.load(f) → converts the JSON text inside the file into a Python object (list of dicts in our case).

import streamlit as st
import json
import os

FILE = "students.json"

# Load existing students
if os.path.exists(FILE):
    with open(FILE, "r") as f:
        students = json.load(f)
else:
    students = []

def save_students():
    with open(FILE, "w") as f:
        json.dump(students, f)

def add_student():
    roll = st.text_input("Enter Roll Number")
    name = st.text_input("Enter Name")
    degree = st.text_input("Enter Degree")
    if st.button("Add"):
        students.append({"roll": roll, "name": name, "degree": degree})
        save_students()
        st.success("Student added successfully!")

def view_students():
    if not students:
        st.info("No students present...")
    else:
        st.subheader("Student List")
        for s in students:
            st.write(f"Roll: {s['roll']} | Name: {s['name']} | Degree: {s['degree']}")

def search_student():
    roll = st.text_input("Enter Roll Number to Search")
    if st.button("Search"):
        for s in students:
            if s["roll"] == roll:
                st.success(f"Roll: {s['roll']} | Name: {s['name']} | Degree: {s['degree']}")
                break
        else:
            st.error("Student not found...")

def delete_student():
    roll = st.text_input("Enter Roll Number to Delete")
    if st.button("Delete"):
        for s in students:
            if s["roll"] == roll:
                students.remove(s)
                save_students()
                st.success("Student removed successfully!")
                break
        else:
            st.error("Student not found...")


# Main
st.title("Student Management System")

choice = st.selectbox("Choose an option", ["Add Student", "View All Students", "Search Student", "Delete Student", "Exit"])

if choice == "Add Student":
    add_student()
elif choice == "View All Students":
    view_students()
elif choice == "Search Student":
    search_student()
elif choice == "Delete Student":
    delete_student()
elif choice == "Exit":
    st.write("BYE!!! VISIT AGAIN")
