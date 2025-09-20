# backend.py
import psycopg2
from psycopg2 import sql

# --- Database Connection ---
def get_db_connection():
    """Establishes a connection to the PostgreSQL database."""
    try:
        conn = psycopg2.connect(
            dbname="PMS",
            user="postgres",
            password="1234",
            host="localhost",
            port="5432"
        )
        return conn
    except psycopg2.Error as e:
        print(f"Error connecting to the database: {e}")
        return None

# --- CRUD Operations for Employees ---
def add_employee(name, manager_id):
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO employees (employee_name, manager_id) VALUES (%s, %s)", (name, manager_id))
        conn.commit()
        conn.close()

def get_employees():
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute("SELECT employee_id, employee_name FROM employees")
            employees = cur.fetchall()
        conn.close()
        return employees
    return []

# --- CRUD Operations for Managers ---
def add_manager(name):
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO managers (manager_name) VALUES (%s)", (name,))
        conn.commit()
        conn.close()


def get_managers():
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute("SELECT manager_id, manager_name FROM managers")
            managers = cur.fetchall()
        conn.close()
        return managers
    return []

# --- CRUD Operations for Goals ---
def add_goal(employee_id, description, due_date, status):
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO goals (employee_id, goal_description, due_date, status) VALUES (%s, %s, %s, %s)",
                (employee_id, description, due_date, status)
            )
        conn.commit()
        conn.close()

def get_goals_for_employee(employee_id):
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute("SELECT goal_id, goal_description, due_date, status FROM goals WHERE employee_id = %s", (employee_id,))
            goals = cur.fetchall()
        conn.close()
        return goals
    return []


def update_goal_status(goal_id, status):
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute("UPDATE goals SET status = %s WHERE goal_id = %s", (status, goal_id))
        conn.commit()
        conn.close()

# --- CRUD Operations for Tasks ---
def add_task(goal_id, description):
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO tasks (goal_id, task_description, status) VALUES (%s, %s, 'Pending Approval')",
                (goal_id, description)
            )
        conn.commit()
        conn.close()

def get_tasks_for_goal(goal_id):
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute("SELECT task_id, task_description, status FROM tasks WHERE goal_id = %s", (goal_id,))
            tasks = cur.fetchall()
        conn.close()
        return tasks
    return []

def approve_task(task_id):
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute("UPDATE tasks SET status = 'Approved' WHERE task_id = %s", (task_id,))
        conn.commit()
        conn.close()

# --- CRUD Operations for Feedback ---
def add_feedback(goal_id, manager_id, feedback_text):
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO feedback (goal_id, manager_id, feedback_text) VALUES (%s, %s, %s)",
                (goal_id, manager_id, feedback_text)
            )
        conn.commit()
        conn.close()

def get_feedback_for_goal(goal_id):
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute("SELECT feedback_text, feedback_date FROM feedback WHERE goal_id = %s", (goal_id,))
            feedback = cur.fetchall()
        conn.close()
        return feedback
    return []

# --- Business Insights ---
def get_goal_status_counts():
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute("SELECT status, COUNT(*) FROM goals GROUP BY status")
            counts = cur.fetchall()
        conn.close()
        return counts
    return []

def get_average_goal_completion_time():
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute("SELECT AVG(completed_date - start_date) FROM goals WHERE status = 'Completed'")
            avg_time = cur.fetchone()[0]
        conn.close()
        return avg_time
    return None

def get_employee_goal_counts():
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT e.employee_name, COUNT(g.goal_id)
                FROM employees e
                JOIN goals g ON e.employee_id = g.employee_id
                GROUP BY e.employee_name
            """)
            counts = cur.fetchall()
        conn.close()
        return counts
    return []


def get_tasks_per_goal_stats():
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT MIN(task_count), MAX(task_count), AVG(task_count)
                FROM (
                    SELECT COUNT(task_id) as task_count
                    FROM tasks
                    GROUP BY goal_id
                ) as task_counts
            """)
            stats = cur.fetchone()
        conn.close()
        return stats
    return (0, 0, 0)