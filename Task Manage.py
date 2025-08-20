import streamlit as st
import pandas as pd

st.set_page_config(page_title="Task Manager", layout="centered")

# Initialize session state
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Title
st.title("📝 Task Manager")

# Add New Task
with st.form("add_task_form", clear_on_submit=True):
    task_text = st.text_input("Enter a new task")
    submitted = st.form_submit_button("Add Task")
    if submitted and task_text:
        st.session_state.tasks.append({"task": task_text, "status": "Pending"})

# Display Tasks
st.subheader("📋 Task List")
if not st.session_state.tasks:
    st.info("No tasks yet. Add one above.")
else:
    for i, task in enumerate(st.session_state.tasks):
        
        cols = st.columns([6, 2, 2])
        # Checkbox to mark done
        is_done = cols[0].checkbox(task["task"], value=(task["status"] == "Done"), key=f"task_{i}")
        # Update status
        st.session_state.tasks[i]["status"] = "Done" if is_done else "Pending"
        # Delete button
        if cols[1].button("❌ Delete", key=f"delete_{i}"):
            st.session_state.tasks.pop(i)
            st.rerun()


# Show task table
if st.session_state.tasks:
    st.subheader("📊 Task Summary")
    df = pd.DataFrame(st.session_state.tasks)
    st.dataframe(df, use_container_width=True)
