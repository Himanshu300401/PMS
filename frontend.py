# frontend.py
import streamlit as st
import backend as be

def manager_view():
    st.title("Manager Dashboard")

    st.sidebar.header("Navigation")
    menu = ["Business Insights", "Manage Employees", "Manage Goals", "Approve Tasks", "Provide Feedback"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Business Insights":
        st.subheader("Business Insights")
        goal_status_counts = be.get_goal_status_counts()
        st.write("Goal Status Counts:")
        st.bar_chart(dict(goal_status_counts))

        avg_completion_time = be.get_average_goal_completion_time()
        st.write(f"Average Goal Completion Time (days): {avg_completion_time}")

        employee_goal_counts = be.get_employee_goal_counts()
        st.write("Employee Goal Counts:")
        st.bar_chart(dict(employee_goal_counts))

        min_tasks, max_tasks, avg_tasks = be.get_tasks_per_goal_stats()
        st.write(f"Tasks per Goal: Min={min_tasks}, Max={max_tasks}, Avg={avg_tasks:.2f}")

    elif choice == "Manage Employees":
        st.subheader("Manage Employees")
        with st.form("add_employee_form"):
            employee_name = st.text_input("Employee Name")
            managers = be.get_managers()
            manager_id = st.selectbox("Manager", options=[m[0] for m in managers], format_func=lambda x: [m[1] for m in managers if m[0] == x][0])
            submitted = st.form_submit_button("Add Employee")
            if submitted:
                be.add_employee(employee_name, manager_id)
                st.success("Employee added successfully!")
        st.write("Current Employees:")
        st.dataframe(be.get_employees())


    elif choice == "Manage Goals":
        st.subheader("Manage Goals")
        employees = be.get_employees()
        employee_id = st.selectbox("Select Employee", options=[e[0] for e in employees], format_func=lambda x: [e[1] for e in employees if e[0] == x][0])

        with st.form("add_goal_form"):
            description = st.text_area("Goal Description")
            due_date = st.date_input("Due Date")
            status = st.selectbox("Status", ["Draft", "In Progress", "Completed", "Cancelled"])
            submitted = st.form_submit_button("Add Goal")
            if submitted:
                be.add_goal(employee_id, description, due_date, status)
                st.success("Goal added successfully!")

        st.write("Employee's Goals:")
        goals = be.get_goals_for_employee(employee_id)
        for goal in goals:
            with st.expander(f"Goal ID: {goal[0]} - {goal[1]}"):
                st.write(f"Due Date: {goal[2]}")
                new_status = st.selectbox("Update Status", ["Draft", "In Progress", "Completed", "Cancelled"], index=["Draft", "In Progress", "Completed", "Cancelled"].index(goal[3]), key=f"status_{goal[0]}")
                if st.button("Update Goal Status", key=f"update_{goal[0]}"):
                    be.update_goal_status(goal[0], new_status)
                    st.success("Goal status updated!")
                    st.experimental_rerun()


    elif choice == "Approve Tasks":
        st.subheader("Approve Tasks")
        employees = be.get_employees()
        employee_id = st.selectbox("Select Employee to View Goals", options=[e[0] for e in employees], format_func=lambda x: [e[1] for e in employees if e[0] == x][0])
        goals = be.get_goals_for_employee(employee_id)
        if goals:
            goal_id = st.selectbox("Select Goal", options=[g[0] for g in goals], format_func=lambda x: [g[1] for g in goals if g[0] == x][0])
            tasks = be.get_tasks_for_goal(goal_id)
            for task in tasks:
                st.write(f"Task: {task[1]}, Status: {task[2]}")
                if task[2] == 'Pending Approval':
                    if st.button(f"Approve Task {task[0]}"):
                        be.approve_task(task[0])
                        st.success(f"Task {task[0]} approved!")
                        st.experimental_rerun()


    elif choice == "Provide Feedback":
        st.subheader("Provide Feedback")
        employees = be.get_employees()
        employee_id = st.selectbox("Select Employee to Give Feedback", options=[e[0] for e in employees], format_func=lambda x: [e[1] for e in employees if e[0] == x][0])
        goals = be.get_goals_for_employee(employee_id)
        if goals:
            goal_id = st.selectbox("Select Goal for Feedback", options=[g[0] for g in goals], format_func=lambda x: [g[1] for g in goals if g[0] == x][0])
            with st.form("feedback_form"):
                feedback_text = st.text_area("Feedback")
                managers = be.get_managers()
                manager_id = st.selectbox("Select Manager", options=[m[0] for m in managers], format_func=lambda x: [m[1] for m in managers if m[0] == x][0])
                submitted = st.form_submit_button("Submit Feedback")
                if submitted:
                    be.add_feedback(goal_id, manager_id, feedback_text)
                    st.success("Feedback submitted!")


def employee_view():
    st.title("Employee Dashboard")

    employees = be.get_employees()
    if employees:
        employee_id = st.selectbox("Select Your Name", options=[e[0] for e in employees], format_func=lambda x: [e[1] for e in employees if e[0] == x][0])
        st.header("Your Goals")
        goals = be.get_goals_for_employee(employee_id)
        if not goals:
            st.write("You have no goals assigned yet.")
        else:
            for goal in goals:
                with st.expander(f"Goal: {goal[1]} (Status: {goal[3]})"):
                    st.write(f"Due Date: {goal[2]}")
                    st.subheader("Tasks")
                    tasks = be.get_tasks_for_goal(goal[0])
                    if tasks:
                        for task in tasks:
                            st.write(f"- {task[1]} (Status: {task[2]})")

                    with st.form(f"add_task_form_{goal[0]}"):
                        task_description = st.text_input("New Task Description")
                        submitted = st.form_submit_button("Add Task")
                        if submitted:
                            be.add_task(goal[0], task_description)
                            st.success("Task submitted for approval!")
                            st.experimental_rerun()
                    st.subheader("Feedback")
                    feedback = be.get_feedback_for_goal(goal[0])
                    if feedback:
                        for fb in feedback:
                            st.write(f"- {fb[0]} (on {fb[1]})")
                    else:
                        st.write("No feedback for this goal yet.")

def main():
    st.sidebar.title("Performance Management System")
    view = st.sidebar.radio("Select Your Role", ("Manager", "Employee"))

    if view == "Manager":
        manager_view()
    else:
        employee_view()

if __name__ == "__main__":
    main()