import psycopg2

# connecting to database
conn = psycopg2.connect(
    host = "localhost",
    database = "revision_db",
    user = "postgres",
    port = 4032,
    password = "Admin"
)
# creating cursor for executiing sql statements

cur = conn.cursor()

cur.execute('''
     CREATE TABLE IF NOT EXISTS students(
       id SERIAL PRIMARY KEY,
       name VARCHAR (200),
       age INT,
       course VARCHAR (100),
        year_joined INT                     )

''')
# save the changes
conn.commit()
print("table student  created succesfully")

# close the cursor
cur.close()

#close the cursor
conn.close()
