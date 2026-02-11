import mysql.connector

conn = mysql.connector.connect(
    host ='localhost',
    user='root',
    password='1234s',

)
my_cursor =conn.cursor()

# my_cursor.execute('CREATE DATABASE intercity_db')
# print('Database created')
my_cursor.execute('SHOW DATABASES')
for db in my_cursor:
    print(db)
my_cursor.close()
conn.close()