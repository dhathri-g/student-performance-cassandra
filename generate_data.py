import random
from cassandra_connection import get_cassandra_session

session = get_cassandra_session()

departments = ["CSE", "ECE", "EEE", "MECH", "IT"]

for i in range(1, 501):
    student_id = f"S{i:03}"
    student_name = f"Student_{i}"
    department = random.choice(departments)
    year = random.randint(1, 4)

    session.execute(
        """
        INSERT INTO students
        (student_id, student_name, department, year)
        VALUES (%s, %s, %s, %s)
        """,
        (student_id, student_name, department, year)
    )

    for semester in range(1, 5):
        attendance = round(random.uniform(40, 100), 2)
        quiz_score = round(random.uniform(30, 100), 2)
        assignment_score = round(random.uniform(30, 100), 2)
        exam_score = round(random.uniform(30, 100), 2)

        session.execute(
            """
            INSERT INTO student_performance
            (student_id, semester, attendance,
             quiz_score, assignment_score, exam_score)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (
                student_id,
                semester,
                attendance,
                quiz_score,
                assignment_score,
                exam_score
            )
        )

print("500 students successfully inserted into Cassandra!")