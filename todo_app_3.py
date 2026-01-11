import streamlit as st

# --- DIALOGS ---

@st.dialog("Add New Task")
def add_task_dialog():
    st.write("Fill in the details for your new task.")
    with st.form("new_task_form", clear_on_submit=True):
        task_name = st.text_input("Task Name")
        description = st.text_area("Description") # New Field
        due_date = st.date_input("Due Date")
        priority = st.selectbox("Priority", ["Low", "Medium", "High"])
        submitted = st.form_submit_button("Add Task")

        if submitted:
            if task_name:
                st.session_state.tasks.append({
                    "name": task_name, 
                    "description": description,
                    "date": due_date,
                    "priority": priority
                })
                st.rerun()
            else:
                st.error("Task name is required.")

@st.dialog("Edit Task")
def edit_task_dialog(index):
    # Fetch existing data
    task = st.session_state.tasks[index]
    
    st.write(f"Editing: **{task['name']}**")
    with st.form("edit_task_form"):
        # Pre-fill fields with existing values
        new_name = st.text_input("Task Name", value=task['name'])
        new_desc = st.text_area("Description", value=task.get('description', ""))
        new_date = st.date_input("Due Date", value=task['date'])
        
        # Calculate index for selectbox
        p_options = ["Low", "Medium", "High"]
        p_index = p_options.index(task['priority']) if task['priority'] in p_options else 0
        new_priority = st.selectbox("Priority", p_options, index=p_index)
        
        submitted = st.form_submit_button("Save Changes")

        if submitted:
            if new_name:
                st.session_state.tasks[index] = {
                    "name": new_name,
                    "description": new_desc,
                    "date": new_date,
                    "priority": new_priority
                }
                st.rerun()
            else:
                st.error("Task name cannot be empty.")

# --- MAIN APP ---

st.title("📝 Task Manager")

if 'tasks' not in st.session_state:
    st.session_state.tasks = []

if st.button("➕ Add New Task"):
    add_task_dialog()

st.divider()

if st.session_state.tasks:
    for i, task in enumerate(st.session_state.tasks):
        with st.container(border=True):
            col1, col2 = st.columns([0.8, 0.2])
            
            with col1:
                st.markdown(f"### {task['name']}")
                st.caption(f"📅 Due: {task['date']} | 🚩 Priority: {task['priority']}")
                if task['description']:
                    st.write(task['description'])
            
            with col2:
                # Edit Button
                if st.button("✏️ Edit", key=f"edit_{i}"):
                    edit_task_dialog(i)
                
                # Delete Button
                if st.button("🗑️ Delete", key=f"del_{i}"):
                    st.session_state.tasks.pop(i)
                    st.rerun()
else:
    st.info("Your todo list is empty!")