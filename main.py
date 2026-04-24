
# from db import connection

# conn = connection()
# cur = conn.cursor()
# conn.autocommit = True

# cur.execute(
#     "CREATE DATABASE shop"
# )
# print("ok")
# cur.execute(
#     """CREATE TABLE praducts(
#     id SERIAL PRIMARY KEY,
#     brend VARCHAR(100),
#     madel VARCHAR(100),
#     price NUMERIC(10,2)
#     )
#     """
# )
# print('ok')
# cur.execute(
#     "INSERT INTO praducts(brand,madel,price) VALUES('Artel','TV 90',1000000)"
# )
# print("ok")
# cur.execute(
#     # "SELECT SUM(price) from praducts"
#     "   SELECT AVG(price) from praducts"
# )
# rows =cur.fetchall()
# for row in rows:
#     print(row)