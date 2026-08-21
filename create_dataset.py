import pandas as pd
import random

data = []

for i in range(200):

    study_hours = random.randint(1, 10)
    attendance = random.randint(60, 100)
    previous_marks = random.randint(35, 95)
    assignment_score = random.randint(40, 100)

    final_marks = (
        study_hours * 4
        + attendance * 0.20
        + previous_marks * 0.45
        + assignment_score * 0.35
        + random.randint(-5, 5)
    )

    if final_marks > 100:
        final_marks = 100

    if final_marks < 0:
        final_marks = 0

    data.append([
        study_hours,
        attendance,
        previous_marks,
        assignment_score,
        round(final_marks)
    ])

df = pd.DataFrame(
    data,
    columns=[
        "Study_Hours",
        "Attendance",
        "Previous_Marks",
        "Assignment_Score",
        "Final_Marks"
    ]
)

df.to_csv("student_data.csv", index=False)

print("Dataset Created Successfully!")