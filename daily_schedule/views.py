from django.shortcuts import render

def timetable(request):
    schedule = [
        {
            "time": "09:00 - 10:00",
            "monday": ("Mathematics", "Dr. Kumar", "A-101"),
            "tuesday": ("Python Programming", "Ms. Priya", "Lab-2"),
            "wednesday": ("Digital Electronics", "Mr. Arun", "A-102"),
            "thursday": ("Mathematics", "Dr. Kumar", "A-101"),
            "friday": ("English", "Ms. Divya", "A-103"),
        },
        {
            "time": "10:00 - 11:00",
            "monday": ("Python Programming", "Ms. Priya", "Lab-2"),
            "tuesday": ("Mathematics", "Dr. Kumar", "A-101"),
            "wednesday": ("Networking", "Mr. Raj", "A-104"),
            "thursday": ("Python Programming", "Ms. Priya", "Lab-2"),
            "friday": ("Digital Electronics", "Mr. Arun", "A-102"),
        },
        {
            "time": "11:00 - 11:15",
            "is_break": True,
            "label": "SHORT BREAK",
        },
        {
            "time": "11:15 - 12:15",
            "monday": ("Digital Electronics", "Mr. Arun", "A-102"),
            "tuesday": ("English", "Ms. Divya", "A-103"),
            "wednesday": ("Mathematics", "Dr. Kumar", "A-101"),
            "thursday": ("Networking", "Mr. Raj", "A-104"),
            "friday": ("Python Programming", "Ms. Priya", "Lab-2"),
        },
        {
            "time": "12:15 - 01:00",
            "monday": ("Networking", "Mr. Raj", "A-104"),
            "tuesday": ("Digital Electronics", "Mr. Arun", "A-102"),
            "wednesday": ("English", "Ms. Divya", "A-103"),
            "thursday": ("English", "Ms. Divya", "A-103"),
            "friday": ("Mathematics", "Dr. Kumar", "A-101"),
        },
        {
            "time": "01:00 - 02:00",
            "is_break": True,
            "label": "LUNCH BREAK",
        },
        {
            "time": "02:00 - 03:00",
            "monday": ("Python Lab", "Ms. Priya", "Lab-2"),
            "tuesday": ("Networking", "Mr. Raj", "A-104"),
            "wednesday": ("Python Lab", "Ms. Priya", "Lab-2"),
            "thursday": ("Digital Electronics", "Mr. Arun", "A-102"),
            "friday": ("Library", "Library Staff", "Library"),
        },
    ]
    return render(request, "daily_schedule/timetable.html", {
        "schedule": schedule,
        "student_name": "Student Name",
        "department": "Computer Science and Engineering",
        "semester": "Semester I",
        "academic_year": "2026 - 2027",
    })
