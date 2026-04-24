# from db import connect

# coon = connect()
# cur = coon.cursor()
# coon.autocommit = True

# cur.execute(
#     """
#     CREATE TABLE IF NOT EXISTS talabalar (
#         id SERIAL PRIMARY KEY,
#         title VARCHAR(100)
#     )

#     """
# )
# print("Jadval yaratildi")

# cur.execute(
#     """CREATE TABLE students(
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100),
#     )"""

# )

# print("Jadval yaratildi")

# cur.execute(
#     """CREATE TABLE enrollees(
#     students_id INTAGER, 
#     subject_id INTAGER,
#     )"""
# )
# print("enrollees yaratildi")

# cur.execute(
#     "INSERT INTO students(name) VALUES ('Ali')"
# )
# cur.execute(
#     "SELECT * FROM students"
# )
# rows = cur.fetchall()
# print(rows)

# cur.execute(
#     "INSERT INTO enrollees(students_id, subject_id) VALUES (3, 1)(3, 2)(3, 3) (3, 4)"
 
# )

# cur.execute(
#     "SELECT students.name, subject.title FROM enrollees"
#     "JOIN students ON students.id = enrollees.students_id"
#     "JOIN subject ON subject.id = enrollees.subject_id"
# )
# rows = cur.fetchall()
# for row in rows:
#     print(row)




# from db import conncet
# conn=conncet()
# cur=conn.cursor()
# conn.autocommit=True

# cur.execute(
#     "CREATE DATABASE avtosalon"
# )
# print("baza yaratildi")

# cur.execute(
#     """CREATE TABLE buyer(
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100)
#     )
#     """
# )
# print("table yaratildi")


# cur.execute(
#     """CREATE TABLE cars(
#     id SERIAL PRIMARY KEY,
#     car VARCHAR(100)
#     )
#     """
# )
# print("cars yaratildi")

# cur.execute(
#     """CREATE TABLE holder(
#     buyer_id INTEGER,
#     car_id INTEGER
#     )
#     """
# )
# print("table yaratildi")

# cur.execute(
#     "INSERT INTO buyer(name) VALUES('salimbek')"
# )
# cur.execute(
#     "INSERT INTO cars(car) VALUES('kadilak escape')"
# )


# cur.execute(
#     "INSERT INTO holder(buyer_id ,car_id) VALUES(1 ,1),(2 ,2) ,(3 ,1),(4 ,2)"
# )

# cur.execute(
#     "SELECT * FROM buyer"
# )

# cur.execute(
#     "SELECT buyer.name ,cars.car FROM holder JOIN buyer ON buyer.id = holder.buyer_id JOIN cars ON cars.id = holder.car_id"
# )


