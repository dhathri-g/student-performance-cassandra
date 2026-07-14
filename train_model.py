import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

from cassandra_connection import get_cassandra_session

session = get_cassandra_session()

rows = session.execute("SELECT * FROM student_performance")

data = []

for row in rows:
    data.append({
        "attendance": row.attendance,
        "quiz_score": row.quiz_score,
        "assignment_score": row.assignment_score,
        "exam_score": row.exam_score
    })

df = pd.DataFrame(data)

# Calculate weighted performance score
df["performance_score"] = (
    df["attendance"] * 0.20
    + df["quiz_score"] * 0.20
    + df["assignment_score"] * 0.20
    + df["exam_score"] * 0.40
)

# Student risk classification
df["at_risk"] = (df["performance_score"] < 55).astype(int)

features = [
    "attendance",
    "quiz_score",
    "assignment_score",
    "exam_score"
]

X = df[features]
y = df["at_risk"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("Model Accuracy:", accuracy)

print("\nClassification Report:")
print(classification_report(y_test, predictions))

joblib.dump(
    model,
    "models/student_risk_model.pkl"
)

print("\nImproved model successfully saved!")