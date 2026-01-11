import streamlit as st

# --- UNIFIED DIALOG FOR ADD/EDIT ---

@st.dialog("Task Details")
def task_form_dialog(edit_index=None):
    # Determine if we are editing or adding
    is_edit = edit_index is not None
    existing_task = st.session_state.tasks[edit_index] if is_edit else None

    # Form logic
    with st.form("task_form", clear_on_submit=True):
        name = st.text_input("Task Name", value=existing_task["name"] if is_edit else "")
        desc = st.text_area("Description", value=existing_task["description"] if is_edit else "")
        date = st.date_input("Due Date", value=existing_task["date"] if is_edit else None)
        priority = st.selectbox(
            "Priority", 
            ["Low", "Medium", "High"], 
            index=["Low", "Medium", "High"].index(existing_task["priority"]) if is_edit else 0
        )
        
        submitted = st.form_submit_button("Save Task" if is_edit else "Add Task")

        if submitted:
            if name:
                new_data = {
                    "name": name,
                    "description": desc,
                    "date": date,
                    "priority": priority
                }
                if is_edit:
                    st.session_state.tasks[edit_index] = new_data
                else:
                    st.session_state.tasks.append(new_data)
                st.rerun()
            else:
                st.error("Task name is required.")

# --- DIALOG FOR VIEWING DETAILS ---

@st.dialog("View Task")
def view_task_dialog(index):
    task = st.session_state.tasks[index]
    st.write(f"### {task['name']}")
    st.write(f"**Priority:** {task['priority']}")
    st.write(f"**Due Date:** {task['date']}")
    st.divider()
    st.write("**Description:**")
    st.write(task['description'] if task['description'] else "_No description provided._")
    
    if st.button("Close"):
        st.rerun()

# --- MAIN APP ---

st.title("📋 Minimalist Todo")

if 'tasks' not in st.session_state:
    st.session_state.tasks = []

if st.button("➕ Add New Task"):
    task_form_dialog()

st.divider()

if st.session_state.tasks:
    for i, task in enumerate(st.session_state.tasks):
        with st.container(border=True):
            # Layout: Name on left, buttons on right
            col1, col2 = st.columns([0.6, 0.4])
            
            with col1:
                st.markdown(f"**{task['name']}**")
                st.caption(f"Due: {task['date']}")
            
            with col2:
                # Horizontal row of action buttons
                btn_col1, btn_col2, btn_col3 = st.columns(3)
                with btn_col1:
                    if st.button("👁️", key=f"view_{i}", help="View Details"):
                        view_task_dialog(i)
                with btn_col2:
                    if st.button("✏️", key=f"edit_{i}", help="Edit Task"):
                        task_form_dialog(i)
                with btn_col3:
                    if st.button("🗑️", key=f"del_{i}", help="Delete"):
                        st.session_state.tasks.pop(i)
                        st.rerun()
else:
    st.info("No tasks yet. Click the button above to start!")