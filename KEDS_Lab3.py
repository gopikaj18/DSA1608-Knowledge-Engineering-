knowledge = {
    "programming": ["Python", "Java", "C++"],
    "artificial intelligence": ["Machine Learning", "Deep Learning", "NLP"],
    "data science": ["Data Analytics", "Statistics", "Data Visualization"],
    "networking": ["Computer Networks", "Cloud Computing"],
    "security": ["Cyber Security", "Cryptography"]
}

interest = input("Enter your area of interest: ").lower()

if interest in knowledge:
    print("Recommended Courses:")
    for course in knowledge[interest]:
        print(course)
else:
    print("No suitable courses found")
