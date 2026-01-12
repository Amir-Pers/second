import sqlite3
from sqlite3 import Error
try:
    con = sqlite3.connect("db.sqlite3")
except Error:
    print(Error)

cur = con.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS website_contact()")
con.commit()