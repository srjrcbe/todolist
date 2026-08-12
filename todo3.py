import streamlit as st
import os

FILE = "tasks.txt"

def load_tasks():
    if not os.path.exists(FILE):
        return []
    tasks = []
    with open(FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            done, text = line.split("|", 1)
            tasks.append({"text": text, "done": done == "1"})
    return tasks

def save_tasks(tasks):
    with open(FILE, "w", encoding="utf-8") as f:
        for t in tasks:
            f.write(f"{'1' if t['done'] else '0'}|{t['text']}\n")

st.title("📝 To-Do List")

if "tasks" not in st.session_state:
    st.session_state.tasks = load_tasks()

# Add new task
new_task = st.text_input("Add a task")
if st.button("Add") and new_task:
    st.session_state.tasks.append({"text": new_task, "done": False})
    save_tasks(st.session_state.tasks)

st.divider()

# Show tasks
for i, task in enumerate(st.session_state.tasks):
    col1, col2 = st.columns([0.8, 0.2])
    with col1:
        checked = st.checkbox(task["text"], value=task["done"], key=f"task_{i}")
        if checked != task["done"]:
            task["done"] = checked
            save_tasks(st.session_state.tasks)
    with col2:
        if st.button("🗑️", key=f"del_{i}"):
            st.session_state.tasks.pop(i)
            save_tasks(st.session_state.tasks)
            st.rerun()

if st.session_state.tasks:
    done_count = sum(t["done"] for t in st.session_state.tasks)
    st.caption(f"{done_count}/{len(st.session_state.tasks)} tasks completed")