-- Create a table for employees
CREATE TABLE employees (
    employee_id SERIAL PRIMARY KEY,
    employee_name VARCHAR(255) NOT NULL,
    manager_id INT
);

-- Create a table for managers
CREATE TABLE managers (
    manager_id SERIAL PRIMARY KEY,
    manager_name VARCHAR(255) NOT NULL
);

-- Create a table for goals
CREATE TABLE goals (
    goal_id SERIAL PRIMARY KEY,
    employee_id INT REFERENCES employees(employee_id),
    goal_description TEXT NOT NULL,
    due_date DATE,
    status VARCHAR(50) CHECK (status IN ('Draft', 'In Progress', 'Completed', 'Cancelled')),
    start_date DATE DEFAULT CURRENT_DATE,
    completed_date DATE
);

-- Create a table for tasks
CREATE TABLE tasks (
    task_id SERIAL PRIMARY KEY,
    goal_id INT REFERENCES goals(goal_id),
    task_description TEXT NOT NULL,
    status VARCHAR(50) CHECK (status IN ('Pending Approval', 'Approved', 'In Progress', 'Completed'))
);

-- Create a table for feedback
CREATE TABLE feedback (
    feedback_id SERIAL PRIMARY KEY,
    goal_id INT REFERENCES goals(goal_id),
    manager_id INT REFERENCES managers(manager_id),
    feedback_text TEXT NOT NULL,
    feedback_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Add foreign key constraint for manager_id in employees table
ALTER TABLE employees
ADD CONSTRAINT fk_manager
FOREIGN KEY (manager_id)
REFERENCES managers(manager_id);