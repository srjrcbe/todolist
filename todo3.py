import streamlit as st

st.title("📝 To-Do List")

if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Add new task
new_task = st.text_input("Add a task")
if st.button("Add") and new_task:
    st.session_state.tasks.append({"text": new_task, "done": False})

st.divider()

# Show tasks
for i, task in enumerate(st.session_state.tasks):
    col1, col2 = st.columns([0.8, 0.2])
    with col1:
        task["done"] = st.checkbox(task["text"], value=task["done"], key=f"task_{i}")
    with col2:
        if st.button("🗑️", key=f"del_{i}"):
            st.session_state.tasks.pop(i)
            st.rerun()

if st.session_state.tasks:
    done_count = sum(t["done"] for t in st.session_state.tasks)
    st.caption(f"{done_count}/{len(st.session_state.tasks)} tasks completed")
