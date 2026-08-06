import sqlite3

connection = sqlite3.connect("local2.db")

cursor = connection.cursor()

list_of_items = [["laundry", 0], ["football match", 0], ["finish CC", 1]]

# (if not exists) makes sure if u run the script again it wont crash

create_Task_table = '''create table if not exists Task(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                is_completed INTEGER
                )'''


cursor.execute(create_Task_table)
for i in range(len(list_of_items)):
  task = f'insert into Task(title, is_completed) values("{list_of_items[i][0]}", {list_of_items[i][1]})'
  cursor.execute(task)


#requied to save changes to database
connection.commit()

connection.close()

# returned = cursor.fetchall()

# print(returned)