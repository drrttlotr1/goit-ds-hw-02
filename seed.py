import faker
from random import randint
import sqlite3

NUMBER_USERS = 10
NUMBER_STATUSES = 3
NUMBER_TASKS = 30

def generate_fake_data(number_users, number_tasks) -> tuple():
    fake_users = []
    fake_emails = []
    fake_tasks = []
    fake_descriptions = []
    fake_data = faker.Faker()

    for _ in range(number_users):
        fake_users.append(fake_data.name())
        fake_emails.append(fake_data.email())

    for _ in range(number_tasks):
        fake_tasks.append(fake_data.sentence(nb_words=6))

    for _ in range(number_tasks - 2):
        fake_descriptions.append(fake_data.text())

    return fake_users, fake_emails, fake_tasks, fake_descriptions

def prepare_data(users, emails, tasks, descriptions) -> tuple():
    for_users = []

    for user in users:
        for_users.append((user, emails[users.index(user)]))

    for_tasks = []

    for task in tasks:
        try:
            description = descriptions[tasks.index(task)]
        except (ValueError, IndexError):
            description = None 
        for_tasks.append((task, description, randint(1, NUMBER_STATUSES), randint(1, NUMBER_USERS-2)))

    return for_users, for_tasks
    

def insert_data_to_db(users, tasks) -> None:

    with sqlite3.connect('script.db') as con:

        cur = con.cursor()

        sql_to_users = """INSERT INTO users(fullname, email)
                               VALUES (?, ?)"""

        cur.executemany(sql_to_users, users)

        sql_to_statuses = """INSERT INTO statuses(name)
                               VALUES (?)"""

        cur.executemany(sql_to_statuses, [("new",), ("in progress",), ("completed",)])

        sql_to_tasks = """INSERT INTO tasks(title, description, status_id, user_id)
                              VALUES (?, ?, ?, ?)"""

        cur.executemany(sql_to_tasks, tasks)

        con.commit()

if __name__ == "__main__":
    users, tasks = prepare_data(*generate_fake_data(NUMBER_USERS, NUMBER_TASKS))
    insert_data_to_db(users, tasks)
