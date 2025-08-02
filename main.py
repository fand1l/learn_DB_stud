import sqlite3


def add_student():
    name = input("Student name: ")
    age = int(input("Student age: "))
    major = input("Student major: ")
    cursor.execute("INSERT INTO students (name, age, major) VALUES (?, ?, ?)", (name, age, major))
    conn.commit()
    print("✅ Success")


def add_course():
    name = input("Course name: ")
    instructor = input("Instructor: ")
    cursor.execute("INSERT INTO courses (course_name, instructor) VALUES (?, ?)", (name, instructor))
    conn.commit()
    print("✅ Success")


def register_student_to_course():
    student_id = int(input("Student ID: "))
    course_id = int(input("Course ID: "))
    cursor.execute("INSERT INTO student_course (student_id, course_id) VALUES (?, ?)", (student_id, course_id))
    conn.commit()
    print("✅ Student was registered for the course")


def list_students():
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        print(row)


def list_courses():
    cursor.execute("SELECT * FROM courses")
    for row in cursor.fetchall():
        print(row)


def students_in_course():
    course_id = int(input("Course ID: "))

    cursor.execute('''
        SELECT students.id, students.name FROM students
        JOIN student_course ON students.id = student_course.student_id,
        WHERE student_course.course_id = ?
    ''', (course_id))

    students = cursor.fetchall()
    print(f"✅ Students was registered for the course {course_id}")
    for student in students:
        print(f"{student[0]} - {student[1]}")


def main_menu():
    while True:
        print("\n📘 [Menu]: ")
        print("🟢 [1] - Add student")
        print("🟢 [2] - Add course")
        print("🟢 [3] - Register student for the course")
        print("🟡 [4] - Show all students")
        print("🟡 [5] - Show all courses")
        print("🟡 [6] - Show all students from the course")
        print("🔴 [0] - Exit")

        choice = input("Choose option(number): ")
        if choice == "1":
            add_student()
        
        elif choice == "2":
            add_course()

        elif choice == "3":
            register_student_to_course()

        elif choice == "4":
            list_students()

        elif choice == "5":
            list_courses()
        
        elif choice == "6":
            students_in_course()
        
        elif choice == "0":
            print("Exiting...")
            break

        else:
            print("Unknown command. Try again")

    try:
        conn.close()
    except NameError:
        pass


if __name__ == "__main__":
    main_menu()
