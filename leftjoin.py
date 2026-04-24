# from db import connect

# coon = connect()
# cur = coon.cursor()
# coon.autocommit = True



# cur.execute(
#     "CREATE DATABASE library"
# )
# cur.execute(
#     """CRAETE TABLE authors(
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100)
#     )"""
# )
# print("create database")
# cur.execute(
#     """CREATE TABLE books(
#     id SERIAL PRIMARY KEY,
#     book_name VARCHAR(100)
#     )"""
# )
# print("books created")

# cur.execute("INSERT INTO books(book_name) VALUES('Sen bir Olam Men Bir Olam')")
# cur.execute(
#     "SELECT authors.name,books.book_name FROM authors LEFT JOIN books ON authors.id=books"

# )
# rows =cur.fetchall()
# for row in rows:
#     print(row)