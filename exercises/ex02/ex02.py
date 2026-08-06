import sqlite3

connection = sqlite3.connect("local.db")

cursor = connection.cursor()

# (if not exists) makes sure if u run the script again it wont crash

create_Task_table = '''create table if not exists Task(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                is_completed INTEGER
                )'''

remove_Task_table = 'drop table Task'

add_task = '''insert into Task(title, is_completed) values("Write the logic to insert two tasks into it, and then query the database to print them out.
", 0)'''

cursor.execute(create_Task_table)
cursor.execute(add_task)

#requied to save changes to database
connection.commit()

connection.close()

# returned = cursor.fetchall()

# print(returned)