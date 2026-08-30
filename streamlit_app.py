from datetime import date

import requests
import streamlit as st

from pathlib import Path

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Personal Task Tracker",
    page_icon="✅",
    layout="wide",
)

def load_css(file_path):
    css = Path(file_path).read_text()
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


load_css("assets/style.css")

st.title("✅ Personal Task Tracker")


def call_api(method, endpoint, **kwargs):
    try:
        response = requests.request(
            method,
            f"{API_URL}{endpoint}",
            timeout=5,
            **kwargs,
        )
        response.raise_for_status()

        if response.status_code == 204:
            return None

        return response.json()

    except requests.RequestException as error:
        st.error(f"API error: {error}")
        return None


with st.sidebar:
    st.header("Add a task")

    with st.form("create_task", clear_on_submit=True):
        title = st.text_input("Title")
        description = st.text_area("Description")
        priority = st.selectbox(
            "Priority",
            ["Low", "Medium", "High"],
            index=1,
        )
        task_status = st.selectbox(
            "Status",
            ["To Do", "In Progress", "Completed"],
        )

        use_due_date = st.checkbox("Add due date")
        due_date = st.date_input("Due date", value=date.today())

        submitted = st.form_submit_button(
            "Add task",
            use_container_width=True,
        )

        if submitted:
            if not title.strip():
                st.warning("Please enter a task title.")
            else:
                payload = {
                    "title": title,
                    "description": description,
                    "priority": priority,
                    "status": task_status,
                    "due_date": (
                        due_date.isoformat() if use_due_date else None
                    ),
                }

                result = call_api("POST", "/tasks", json=payload)

                if result:
                    st.success("Task added.")
                    st.rerun()


tasks = call_api("GET", "/tasks")

if tasks is None:
    st.stop()

if not tasks:
    st.info("No tasks have been added yet.")
    st.stop()

total = len(tasks)
completed = sum(task["status"] == "Completed" for task in tasks)
pending = total - completed
overdue = sum(
    bool(task["due_date"])
    and task["due_date"] < date.today().isoformat()
    and task["status"] != "Completed"
    for task in tasks
)

column1, column2, column3, column4 = st.columns(4)
column1.metric("Total", total)
column2.metric("Pending", pending)
column3.metric("Completed", completed)
column4.metric("Overdue", overdue)

st.divider()

for task in tasks:
    status_icon = "✅" if task["status"] == "Completed" else "⬜"

    with st.expander(
        f"{status_icon} {task['title']} — {task['priority']}"
    ):
        st.write(task["description"] or "No description")
        st.write(f"**Status:** {task['status']}")
        st.write(f"**Due date:** {task['due_date'] or 'Not set'}")

        complete_column, reopen_column, delete_column = st.columns(3)

        if complete_column.button(
            "Complete",
            key=f"complete-{task['id']}",
            disabled=task["status"] == "Completed",
        ):
            call_api("PATCH", f"/tasks/{task['id']}/complete")
            st.rerun()

        if reopen_column.button(
            "Reopen",
            key=f"reopen-{task['id']}",
            disabled=task["status"] != "Completed",
        ):
            call_api("PATCH", f"/tasks/{task['id']}/reopen")
            st.rerun()

        if delete_column.button(
            "Delete",
            key=f"delete-{task['id']}",
            type="primary",
        ):
            call_api("DELETE", f"/tasks/{task['id']}")
            st.rerun()

        with st.form(f"edit-{task['id']}"):
            st.subheader("Edit task")

            edited_title = st.text_input(
                "Title",
                value=task["title"],
            )
            edited_description = st.text_area(
                "Description",
                value=task["description"],
            )
            edited_priority = st.selectbox(
                "Priority",
                ["Low", "Medium", "High"],
                index=["Low", "Medium", "High"].index(
                    task["priority"]
                ),
            )
            edited_status = st.selectbox(
                "Status",
                ["To Do", "In Progress", "Completed"],
                index=["To Do", "In Progress", "Completed"].index(
                    task["status"]
                ),
            )

            current_due_date = (
                date.fromisoformat(task["due_date"])
                if task["due_date"]
                else date.today()
            )
            keep_due_date = st.checkbox(
                "Use due date",
                value=bool(task["due_date"]),
            )
            edited_due_date = st.date_input(
                "Due date",
                value=current_due_date,
            )

            save_changes = st.form_submit_button("Save changes")

            if save_changes:
                payload = {
                    "title": edited_title,
                    "description": edited_description,
                    "priority": edited_priority,
                    "status": edited_status,
                    "due_date": (
                        edited_due_date.isoformat()
                        if keep_due_date
                        else None
                    ),
                }

                result = call_api(
                    "PUT",
                    f"/tasks/{task['id']}",
                    json=payload,
                )

                if result:
                    st.success("Task updated.")
                    st.rerun()