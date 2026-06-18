import pandas as pd
from datetime import datetime

def calculate_priority(difficulty, days_left):

    score = 0

    if difficulty == "Hard":
        score += 3
    elif difficulty == "Medium":
        score += 2
    else:
        score += 1

    if days_left <= 7:
        score += 5
    elif days_left <= 15:
        score += 3
    else:
        score += 1

    return score


def generate_timetable(subjects, difficulties, exam_dates,
                       hours_per_day, days):

    weighted_subjects = []

    today = datetime.today()

    for subject, difficulty, exam_date in zip(
            subjects, difficulties, exam_dates):

        exam = datetime.strptime(exam_date, "%Y-%m-%d")

        days_left = (exam - today).days

        priority = calculate_priority(
            difficulty,
            days_left
        )

        weighted_subjects.extend([subject] * priority)

    timetable = []

    index = 0

    for day in range(1, days + 1):

        for hour in range(1, hours_per_day + 1):

            subject = weighted_subjects[
                index % len(weighted_subjects)
            ]

            timetable.append([
                f"Day {day}",
                f"Hour {hour}",
                subject
            ])

            index += 1

        timetable.append([
            f"Day {day}",
            "Revision",
            "Revision Session"
        ])

    return pd.DataFrame(
        timetable,
        columns=["Day", "Slot", "Subject"]
    )