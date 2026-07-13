from database_connection import get_connection


def add_student():

    conn = get_connection()
    cursor = conn.cursor()

    roll = int(input("Enter Roll Number: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")


    query = """
    INSERT INTO students
    VALUES(%s,%s,%s,%s)
    """

    data = (roll,name,age,course)


    cursor.execute(query,data)

    conn.commit()

    print("Student Added Successfully")

    cursor.close()
    conn.close()



def view_students():

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        "SELECT * FROM students"
    )


    records = cursor.fetchall()


    for row in records:
        print(row)


    cursor.close()
    conn.close()



def search_student():

    conn = get_connection()
    cursor = conn.cursor()


    roll = int(input("Enter Roll Number: "))


    cursor.execute(
        "SELECT * FROM students WHERE roll_no=%s",
        (roll,)
    )


    result = cursor.fetchone()


    if result:
        print(result)

    else:
        print("Student Not Found")


    cursor.close()
    conn.close()



def update_student():

    conn = get_connection()
    cursor = conn.cursor()


    roll = int(input("Enter Roll Number: "))

    course = input(
        "Enter New Course: "
    )


    cursor.execute(
        """
        UPDATE students
        SET course=%s
        WHERE roll_no=%s
        """,
        (course,roll)
    )


    conn.commit()

    print("Updated Successfully")


    cursor.close()
    conn.close()



def delete_student():

    conn = get_connection()
    cursor = conn.cursor()


    roll=int(input("Enter Roll Number: "))


    cursor.execute(
        "DELETE FROM students WHERE roll_no=%s",
        (roll,)
    )


    conn.commit()


    print("Deleted Successfully")


    cursor.close()
    conn.close()