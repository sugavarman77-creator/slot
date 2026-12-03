from django.shortcuts import render


DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

# Example slots are shown because no official timetable was included in the
# assignment files. Replace these values with the student's actual schedule.
PERIODS = [
    {"number": 1, "time": "08:30 – 09:20"},
    {"number": 2, "time": "09:20 – 10:10"},
    {"number": 3, "time": "10:25 – 11:15"},
    {"number": 4, "time": "11:15 – 12:05"},
    {"number": 5, "time": "13:00 – 13:50"},
    {"number": 6, "time": "13:50 – 14:40"},
]

SCHEDULE = {
    "Monday": ["Mathematics", "English", "Computing", "Science", "Computing Lab", "Computing Lab"],
    "Tuesday": ["English", "Mathematics", "Science", "Computing", "Library", "Study Period"],
    "Wednesday": ["Science", "Computing", "Mathematics", "English", "Science Lab", "Science Lab"],
    "Thursday": ["Computing", "Science", "English", "Mathematics", "Project Work", "Project Work"],
    "Friday": ["Mathematics", "English", "Computing", "Science", "Library", "Sports"],
}

PRACTICAL_SUBJECTS = {"Computing Lab", "Science Lab", "Project Work"}
ACTIVITY_SUBJECTS = {"Library", "Study Period", "Sports"}


def _class_entry(subject):
    if subject in PRACTICAL_SUBJECTS:
        kind = "practical"
    elif subject in ACTIVITY_SUBJECTS:
        kind = "activity"
    else:
        kind = "lecture"
    return {"name": subject, "kind": kind}


def home(request):
    rows = [
        {
            **period,
            "classes": [
                _class_entry(SCHEDULE[day][period["number"] - 1])
                for day in DAYS
            ],
        }
        for period in PERIODS
    ]
    return render(
        request,
        "timetable.html",
        {"days": DAYS, "rows": rows},
    )
