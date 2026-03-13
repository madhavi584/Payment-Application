import sqlite3

conn = sqlite3.connect("database.db")

conn.execute("CREATE TABLE users(username TEXT,password TEXT)")
conn.execute("CREATE TABLE payments(user TEXT,amount INT,method TEXT)")

conn.close()

print("Database Created Successfully")