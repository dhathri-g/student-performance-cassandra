import streamlit as st
import pandas as pd
import joblib

from cassandra_connection import get_cassandra_session

st.set_page_config(
    page_title="Student Performance Analytics",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Performance Analytics System")
st.caption(
    "Distributed Student Analytics using Apache Cassandra and Machine Learning"
)

session = get_cassandra_session()

# Fetch performance data
performance_rows = session.execute(
    "SELECT * FROM student_performance"
)

performance_data = []

for row in performance_rows:
    performance_data.append({
        "student_id": row.student_id,
        "semester": row.semester,
        "attendance": row.attendance,
        "quiz_score": row.quiz_score,
        "assignment_score": row.assignment_score,
        "exam_score": row.exam_score
    })

df = pd.DataFrame(performance_data)

# Fetch student data
student_rows = session.execute("SELECT * FROM students")

student_data = []

for row in student_rows:
    student_data.append({
        "student_id": row.student_id,
        "student_name": row.student_name,
        "department": row.department,
        "year": row.year
    })

students_df = pd.DataFrame(student_data)

# Load ML model
model = joblib.load("models/student_risk_model.pkl")

features = [
    "attendance",
    "quiz_score",
    "assignment_score",
    "exam_score"
]

df["risk"] = model.predict(df[features])

# Dashboard metrics
total_students = students_df["student_id"].nunique()
total_records = len(df)

at_risk_students = df[
    df["risk"] == 1
]["student_id"].nunique()

safe_students = total_students - at_risk_students

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", total_students)
col2.metric("Performance Records", total_records)
col3.metric("At-Risk Students", at_risk_students)
col4.metric("Safe Students", safe_students)

st.divider()

# Semester filter
st.sidebar.header("Dashboard Filters")

semester = st.sidebar.selectbox(
    "Select Semester",
    ["All", 1, 2, 3, 4]
)

filtered_df = df.copy()

if semester != "All":
    filtered_df = df[df["semester"] == semester]

# Average performance
st.subheader("📊 Average Student Performance")

average_scores = filtered_df[features].mean()

st.bar_chart(average_scores)

# Department analytics
st.subheader("🏫 Department Analytics")

merged_df = filtered_df.merge(
    students_df,
    on="student_id",
    how="left"
)

department_performance = (
    merged_df.groupby("department")["exam_score"]
    .mean()
    .sort_values(ascending=False)
)

st.bar_chart(department_performance)

# At-risk students
st.subheader("⚠️ At-Risk Student Records")

at_risk_df = merged_df[
    merged_df["risk"] == 1
]

st.dataframe(
    at_risk_df[
        [
            "student_id",
            "student_name",
            "department",
            "semester",
            "attendance",
            "quiz_score",
            "assignment_score",
            "exam_score"
        ]
    ],
    use_container_width=True
)

# Student search
st.subheader("🔍 Search Student")

student_id = st.text_input(
    "Enter Student ID (Example: S001)"
)

if student_id:
    student_result = merged_df[
        merged_df["student_id"].str.upper()
        == student_id.upper()
    ]

    if student_result.empty:
        st.warning("Student not found")
    else:
        st.dataframe(
            student_result,
            use_container_width=True
        )

# Risk prediction
st.subheader("🤖 Student Risk Prediction")

col1, col2 = st.columns(2)

with col1:
    attendance = st.slider(
        "Attendance",
        0,
        100,
        75
    )

    quiz = st.slider(
        "Quiz Score",
        0,
        100,
        70
    )

with col2:
    assignment = st.slider(
        "Assignment Score",
        0,
        100,
        70
    )

    exam = st.slider(
        "Exam Score",
        0,
        100,
        70
    )

if st.button("Predict Student Risk"):
    input_data = pd.DataFrame(
        [[attendance, quiz, assignment, exam]],
        columns=features
    )

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.error(
            "⚠️ Student is AT RISK"
        )
    else:
        st.success(
            "✅ Student Performance is SAFE"
        )

st.divider()

st.caption(
    "Built using Python, Apache Cassandra, "
    "Pandas, Scikit-learn and Streamlit"
)