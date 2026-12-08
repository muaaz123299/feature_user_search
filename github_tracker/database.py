import sqlite3
conn=sqlite3.connect("user.db")
cursor=conn.cursor()
cursor.execute("""
       CREATE TABLE IF NOT EXISTS users(
       id INTEGER PRIMARY KEY,
       first_name TEXT,
       last_name TEXT,
       age INTEGER,
       email TEXT
       )
""")
data=[
    (1,"Emily","Johson",29,"emily.johnson@x.dummyjson.com")
]
cursor.executemany("INSERT INTO  users(id,first_name,last_name,age,email) VALUES(?,?,?,?,?)",data)
cursor.execute("SELECT * FROM users")
print(cursor.fetchall())
conn.close()