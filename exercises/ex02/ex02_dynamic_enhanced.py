import sqlite3

connection = sqlite3.connect("local3.db")

cursor = connection.cursor()
# added ' at the end of the first item.. it will cause problems if it we added the itemes with "{list_of_items[i][0]}"
list_of_items = [["laundry'", 0], ["football match", 0], ["finish CC", 1]]


# (if not exists) makes sure if u run the script again it wont crash
create_Task_table = '''create table if not exists Task(
                      id INTEGER PRIMARY KEY AUTOINCREMENT,
                      title TEXT,
                      is_completed INTEGER
                      )'''


cursor.execute(create_Task_table)

for i in range(len(list_of_items)):
  # ?, ? will be rplaced with the tupple elements of the second paramiter or execure()
  task = f'insert into Task(title, is_completed) values(?,?)'

  tpl = (list_of_items[i][0], list_of_items[i][1])
  print(tpl)
  cursor.execute(task, tpl)


#requied to save changes to database
connection.commit()

connection.close()
