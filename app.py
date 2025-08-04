import streamlit as st

st.set_page_config(page_title="To-Do-List", layout="centered")

st.title("Personal To DO List")

# Initialize session state

if "task" not in st.session_state:
    st.session_state.task = []
# Create a list to hold tasks to delete
tasks_to_delete = []


# Add New Task
with st.form(key="new_task_form"):
    new_task = st.text_input(
        "Enter New Task", value="")
    submitted = st.form_submit_button("Add Task")

    if submitted and new_task.strip != "":
        st.session_state.task.append({"task": new_task, "done": False})

st.subheader("Your Tasks")

if st.session_state.task:
    for i, tasK in enumerate(st.session_state.task):
        col1, col2, col3 = st.columns([0.1, 0.8, 0.1])

        with col1:
            done = st.checkbox("", value=tasK["done"], key=f"done_{i}")
            st.session_state.task[i]["done"] = done
        with col2:
            st.markdown(f"<strike>{tasK['task']}" if tasK['done']
                        else tasK['task'], unsafe_allow_html=True)
        with col3:
            if st.button("🗑️", key=f"delete_{i}"):
                tasks_to_delete.append(i)

    # Remove tasks after the loop finishes
                for i in sorted(tasks_to_delete, reverse=True):

                    st.session_state.task.pop(i)
                st.rerun()


else:
    st.info("No tasks yet Please Add")
