import csv

categories = {
    "Admission": "Admission information is available on the college website and admission office.",
    "Fees": "Fee details are available on the college website and accounts office.",
    "Library": "The library is open from 9 AM to 5 PM on working days.",
    "Hostel": "Hostel facilities are available for boys and girls.",
    "Scholarship": "Scholarship applications can be submitted through the National Scholarship Portal.",
    "Placement": "The placement cell organizes campus recruitment every year.",
    "Examination": "Exam schedules are published on the student portal.",
    "Result": "Results are available on the university website.",
    "Attendance": "Students must maintain at least 75% attendance.",
    "Transport": "College buses are available on major routes.",
    "Timetable": "The latest timetable is available on the student portal.",
    "Faculty": "Faculty details are available on the college website.",
    "Sports": "Indoor and outdoor sports facilities are available.",
    "Canteen": "The canteen is open from 8 AM to 5 PM.",
    "Medical": "Medical assistance is available on campus.",
    "WiFi": "Campus WiFi is available for students.",
    "ID Card": "Student ID cards are issued after admission.",
    "Internship": "Students can apply for internships from the third year.",
    "Certificates": "Certificates are issued by the administration office.",
    "Documents": "Required documents are listed on the admission portal."
}

templates = [
    "What is {}?",
    "Tell me about {}.",
    "How do I apply for {}?",
    "Explain {}.",
    "Where can I get {} information?",
    "Can you help me with {}?",
    "How does {} work?",
    "Who should I contact about {}?",
    "What are the rules for {}?",
    "Give me details about {}."
]

with open("student_faq.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["question", "answer"])

    for category, answer in categories.items():
        for i in range(1, 6):
            for template in templates:
                writer.writerow([f"{template.format(category)} {i}", answer])

print("✅ student_faq.csv created successfully!")