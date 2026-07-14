import pandas as pd
from cassandra_connection import get_cassandra_session

session = get_cassandra_session()

rows = session.execute("SELECT * FROM student_performance")

data = []

for row in rows:
    data.append({
        "student_id": row.student_id,
        "semester": row.semester,
        "attendance": row.attendance,
        "quiz_score": row.quiz_score,
        "assignment_score": row.assignment_score,
        "exam_score": row.exam_score
    })

df = pd.DataFrame(data)

print("Total Performance Records:", len(df))
print("\nAverage Scores:")
print(df[
    ["attendance", "quiz_score", "assignment_score", "exam_score"]
].mean())

at_risk = df[
    (df["attendance"] < 60) |
    (df["exam_score"] < 40)
]

print("\nAt-Risk Records:", len(at_risk))
print(at_risk.head())