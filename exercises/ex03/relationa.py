import sqlite3

connection = sqlite3.connect("local.db")

#required
connection.execute("PRAGMA foreign_keys = ON")

cursor = connection.cursor()

create_users_table = '''create table if not exists Users(
                        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                        username TEXT UNIQUE
                        )'''

create_Task_table = ''' create table if not exists Task(
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT ,
                        is_completed INTEGER,
                        user_id INTEGER,
                        FOREIGN KEY (user_id) REFERENCES Users (user_id) 
                        )'''

remove_Task_table = 'drop table Task'
add_user = '''insert into Users(username) values("ayoub2")'''
add_task = '''insert into Task(title, is_completed, user_id) values("Write the logic to insert two tasks into it, and then query the database to print them out.
", 0, 1)'''
# try:
#     cursor.execute(create_users_table)
#     cursor.execute(add_user)
#     cursor.execute(create_Task_table)
#     print("created tables and added a user successfuly!")
#     cursor.execute(add_task)
# except BaseException as e:
#     print(e)
#requied to save changes to database

fetch_user_tasks = '''SELECT * FROM Task WHERE user_id = 1'''

returned = connection.execute(fetch_user_tasks).fetchall()
print(returned)

connection.commit()

connection.close()

# returned = cursor.fetchall()

# print(returned)




# connect to a database -> sqlite3.connect()
# create a user table   ->  create table user( user_id INTEGER AUTOINCREAMENT PRIMARY KEY, username TEXT )
# create a task table   ->  create able task( user_id INTEGER FOREIGN KEY (user_id) REFERENCES user(user_id), task_title TEXT, ...)
# add a task to a user  ->  insert into task(user_id, task_title, ..) values (101, "task...", ..)

