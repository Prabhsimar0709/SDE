
import streamlit as st
import sqlite3

# Database connection
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    roll_no INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    course TEXT
)
""")
conn.commit()

st.title("🎓 Student Record Management System")

menu = st.sidebar.selectbox(
    "Select Operation",
    ["Create", "Read", "Update", "Delete"]
)

# CREATE
if menu == "Create":
    st.header("Add Student")

    roll = st.number_input("Roll Number", min_value=1, step=1)
    name = st.text_input("Student Name")
    age = st.number_input("Age", min_value=1, step=1)
    course = st.text_input("Course")

    if st.button("Add Student"):
        if name.strip() and course.strip():
            try:
                cursor.execute(
                    "INSERT INTO students VALUES (?, ?, ?, ?)",
                    (roll, name, age, course)
                )
                conn.commit()
                st.success("Student added successfully!")
            except sqlite3.IntegrityError:
                st.error("Roll number already exists!")
        else:
            st.warning("Please enter all details.")

# READ
elif menu == "Read":
    st.header("Student Records")

    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    if data:
        st.dataframe([
            {
                "Roll Number": row[0],
                "Name": row[1],
                "Age": row[2],
                "Course": row[3]
            }
            for row in data
        ])
    else:
        st.info("No student records found.")

# UPDATE
elif menu == "Update":
    st.header("Update Student")

    roll = st.number_input("Enter Roll Number", min_value=1, step=1)
    name = st.text_input("New Name")
    age = st.number_input("New Age", min_value=1, step=1)
    course = st.text_input("New Course")

    if st.button("Update Student"):
        if name.strip() and course.strip():
            cursor.execute(
                "UPDATE students SET name=?, age=?, course=? WHERE roll_no=?",
                (name, age, course, roll)
            )
            conn.commit()

            if cursor.rowcount > 0:
                st.success("Student updated successfully!")
            else:
                st.error("Student not found!")
        else:
            st.warning("Please enter all details.")

# DELETE
elif menu == "Delete":
    st.header("Delete Student")

    roll = st.number_input("Enter Roll Number", min_value=1, step=1)

    if st.button("Delete Student"):
        cursor.execute(
            "DELETE FROM students WHERE roll_no=?",
            (roll,)
        )
        conn.commit()

        if cursor.rowcount > 0:
            st.success("Student deleted successfully!")
        else:
            st.error("Student not found!")

conn.close()
