import sqlite3

create_table = """
CREATE TABLE IF NOT EXISTS contats (
    contat_id INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL
);
"""

conn = sqlite3.connect("text.db")
cursor = conn.cursor()
cursor.execute(create_table)
conn.commit()


insert_command = """
INSERT INTO contats(first_name, last_name)
VALUES("aa", "bb");
"""


cursor = conn.cursor()
cursor.execute(insert_command)
conn.commit()


cursor = conn.cursor()
cursor.execute("select * from contats;")
print(cursor.fetchall())
conn.close()

