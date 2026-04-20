import sqlite3

def execute_query(sql: str) -> list:
    with sqlite3.connect('script.db') as con:
        cur = con.cursor()
        cur.execute(sql)
        return cur.fetchall()

select_by_user_id = """
SELECT *
FROM tasks as t
WHERE t.user_id = 1
"""

select_by_status = """
SELECT *
FROM tasks as t
LEFT JOIN statuses as s ON t.status_id = s.id
WHERE s.name = 'new'
"""

change_status_by_task_id = """
UPDATE tasks
SET status_id = (SELECT id FROM statuses WHERE name = 'in progress')
WHERE id = 2
"""
select_users_without_tasks = """
SELECT u.id, u.fullname, u.email
FROM users as u
LEFT JOIN tasks as t ON u.id = t.user_id
WHERE t.id IS NULL
"""

add_task_for_user_by_id = """
INSERT INTO tasks(title, description, status_id, user_id)
VALUES ('New task', 'Description for new task', 1, 8)
"""

select_tasks_without_status_completed = """
SELECT *
FROM tasks as t
LEFT JOIN statuses as s ON t.status_id = s.id
WHERE s.name != 'completed'
"""

delete_tasks_by_task_id = """
DELETE FROM tasks
WHERE id = 31
"""

select_users_with_email_example_net = """
SELECT *
FROM users
WHERE email LIKE '%@example.net'
"""

update_user_name_by_id = """
UPDATE users
SET fullname = 'Svitlana Melnyk'
WHERE id = 1
"""

select_tasks_and_count_by_status = """
SELECT s.name, COUNT(t.id) as task_count
FROM statuses as s
LEFT JOIN tasks as t ON s.id = t.status_id
GROUP BY s.name
"""

select_tasks_with_users_email_like_example_com = """
SELECT *
FROM tasks as t
LEFT JOIN users as u ON t.user_id = u.id
WHERE u.email LIKE '%@example.com'
"""

select_tasks_with_out_description = """
SELECT *
FROM tasks
WHERE description IS NULL
"""

select_users_and_tasks_with_status_in_progress = """
SELECT *
FROM tasks as t
INNER JOIN users as u ON t.user_id = u.id
WHERE t.status_id = (SELECT id FROM statuses WHERE name = 'in progress')
"""

select_users_and_count_their_tasks = """
SELECT u.id, u.fullname, COUNT(t.id) as task_count
FROM tasks as t
LEFT JOIN users as u ON t.user_id = u.id
GROUP BY u.id, u.fullname
"""

print(execute_query(select_users_and_count_their_tasks))