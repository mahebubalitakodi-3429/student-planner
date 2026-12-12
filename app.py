import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Smart Student Planner",
    page_icon="📚",
    layout="wide"
)

# Application Title
st.title("📚 Smart Student Planner")
st.write("Plan your study hours smartly and prepare better for your exams!")

st.divider()

# Sidebar Inputs
st.sidebar.header("⚙️ Student Information")

num_students = st.sidebar.number_input(
    "Number of Students",
    min_value=1,
    max_value=500,
    value=1,
    step=1
)

daily_hours = st.sidebar.slider(
    "Daily Study Hours",
    min_value=1,
    max_value=15,
    value=5
)

exam_days = st.sidebar.slider(
    "Days Until Exams",
    min_value=1,
    max_value=180,
    value=30
)

# Calculate Total Available Hours
total_hours = daily_hours * exam_days

st.subheader("📊 Study Overview")

# Display Metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Students", num_students)
col2.metric("Daily Study Hours", f"{daily_hours} Hours")
col3.metric("Days Until Exams", exam_days)

st.divider()

# Total Study Hours
st.subheader("⏳ Total Available Study Hours")

col1, col2 = st.columns(2)

col1.metric(
    "Study Hours Per Student",
    f"{total_hours} Hours"
)

col2.metric(
    "Total Hours for All Students",
    f"{total_hours * num_students} Hours"
)

st.divider()

# Subject Allocation
st.subheader("📖 Subject-wise Study Planner")

st.write(
    "Adjust the sliders to set the priority of each subject. "
    "Study hours will be distributed according to these priorities."
)

subjects = [
    "Mathematics",
    "Science",
    "English",
    "Computer Science",
    "Social Studies"
]

priorities = {}

# Create Subject Sliders
for subject in subjects:
    priorities[subject] = st.slider(
        f"{subject} Priority",
        min_value=1,
        max_value=10,
        value=5
    )

# Calculate Total Priority
total_priority = sum(priorities.values())

st.divider()

# Calculate Subject-wise Hours
st.subheader("📈 Your Study Schedule")

for subject, priority in priorities.items():

    subject_hours = (priority / total_priority) * total_hours

    total_subject_hours = subject_hours * num_students

    col1, col2 = st.columns([2, 1])

    with col1:
        st.write(f"**{subject}**")

        st.progress(
            int((priority / total_priority) * 100)
        )

    with col2:
        st.metric(
            "Hours Per Student",
            f"{subject_hours:.1f} hrs"
        )

    st.caption(
        f"Total hours for {num_students} student(s): "
        f"{total_subject_hours:.1f} hours"
    )

st.divider()

# Study Recommendation
st.subheader("💡 Study Recommendation")

if exam_days <= 7:
    st.warning(
        "Your exams are very close! Focus on revision "
        "and important topics."
    )

elif exam_days <= 30:
    st.info(
        "Create a consistent daily study routine "
        "and complete your important chapters."
    )

else:
    st.success(
        "You have sufficient preparation time. "
        "Follow your study schedule consistently."
    )

# Footer
st.divider()

st.markdown(
    "<center>Made with ❤️ using Python and Streamlit</center>",
    unsafe_allow_html=True
)