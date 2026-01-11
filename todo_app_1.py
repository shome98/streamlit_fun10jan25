import streamlit as st

# Initialize session state for task storage
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Modal function for adding tasks
@st.dialog("Add a New Task")
def add_task_modal():
    task_input = st.text_input("Task name", placeholder="What needs to be done?")
    priority = st.selectbox("Priority", ["Low", "Medium", "High"])
    
    if st.button("Submit"):
        if task_input:
            st.session_state.tasks.append({"task": task_input, "priority": priority, "done": False})
            st.rerun()  # Refresh app to show new task
        else:
            st.error("Please enter a task name.")

# Main UI
st.title("✅ Modal ToDo App")

if st.button("➕ Add Task"):
    add_task_modal()

st.divider()

# Display tasks
if not st.session_state.tasks:
    st.info("No tasks yet. Click the button above to add one!")
else:
    for i, t in enumerate(st.session_state.tasks):
        cols = st.columns([0.1, 0.7, 0.2])
        
        # Checkbox for completion
        done = cols[0].checkbox("Done", value=t["done"], key=f"check_{i}")
        st.session_state.tasks[i]["done"] = done
        
        # Task text and priority label
        task_style = f"~{t['task']}~" if done else t['task']
        cols[1].markdown(f"*{task_style}* ({t['priority']})")
        
        # Delete button
        if cols[2].button("🗑️", key=f"del_{i}"):
            st.session_state.tasks.pop(i)
            st.rerun()