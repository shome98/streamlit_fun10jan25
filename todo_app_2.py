import streamlit as st

# Function decorated with @st.dialog to create the modal
@st.dialog("Add New Task", dismissible=True)
def add_task_dialog():
    st.write("Fill in the details for your new task.")
    with st.form("new_task_form", clear_on_submit=True):
        task_name = st.text_input("Task Name")
        due_date = st.date_input("Due Date")
        priority = st.selectbox("Priority", ["Low", "Medium", "High"])
        submitted = st.form_submit_button("Add Task")

        if submitted and task_name:
            # Store the new task data in session state
            st.session_state.tasks.append({"name": task_name, "date": due_date,"proirity":priority, "completed": False})
            st.success(f"Task '{task_name}' added!")
            # st.rerun() is called to close the dialog and refresh the main app
            st.rerun()
        elif submitted and not task_name:
            st.warning("Task name cannot be empty.")


# Main app logic
st.title("Modal-Based Todo App")

# Initialize session state for tasks if it doesn't exist
if 'tasks' not in st.session_state:
    st.session_state.tasks = []

# Button to open the modal dialog
if st.button("➕ Add New Task"):
    add_task_dialog()

# Display the todo list
if st.session_state.tasks:
    st.subheader("Current Tasks")
    # Use st.columns for layout if desired
    for i, task in enumerate(st.session_state.tasks):
        col1, col2, col3 = st.columns([0.6, 0.3, 0.1])
        with col1:
            st.markdown(f"*{task['name']}*")
        with col2:
            st.write(f"Due: {task['date']}")
        with col3:
            # Button to mark as complete or delete (logic not fully implemented but shows structure)
            if st.button("❌", key=f"del_{i}"):
                st.session_state.tasks.pop(i)
                st.rerun()
else:
    st.info("Your todo list is empty!")