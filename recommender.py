# STUDENT COURSE AND CAREER RECOMMENDATION SYSTEM

def recommend_courses(student):

    interest = student.get("interest", "").lower()
    skills = student.get("skills", "").lower()
    preferred = student.get("preferred_course", "").lower()
    qualification = student.get("qualification", "").lower()
    percentage = float(student.get("percentage", 0))

    courses = []

    # Computer Science
    if any(word in interest + skills for word in
           ["computer", "technology", "programming", "python", "java"]):

        courses.append({
            "name": "B.Sc Computer Science",
            "description": "Learn programming, software and computer systems.",
            "eligibility": "12th pass; check subject and college cutoff requirements."
        })

        courses.append({
            "name": "BCA",
            "description": "Learn computer applications and software development.",
            "eligibility": "12th pass; check college-specific requirements."
        })

    # Mathematics
    if "math" in interest:
        courses.append({
            "name": "B.Sc Mathematics",
            "description": "Study mathematics and its applications.",
            "eligibility": "12th with Mathematics; check college requirements."
        })

    # Commerce
    if any(word in interest for word in
           ["commerce", "accounting", "business", "finance"]):

        courses.append({
            "name": "B.Com",
            "description": "Learn accounting, finance and business.",
            "eligibility": "12th pass; check college-specific requirements."
        })

    # Preferred course matching
    if preferred:
        for course in courses:
            if preferred in course["name"].lower():
                course["description"] += " Matches your preferred course."

    # Remove duplicate recommendations
    unique_courses = []
    seen = set()

    for course in courses:
        if course["name"] not in seen:
            unique_courses.append(course)
            seen.add(course["name"])

    return unique_courses


def recommend_careers(student):

    skills = student.get("skills", "").lower()
    interest = student.get("interest", "").lower()
    goal = student.get("career_goal", "").lower()

    careers = []

    # Skill-based recommendations
    if "python" in skills:
        careers.append("Python Developer")

    if "java" in skills:
        careers.append("Java Developer")

    if "html" in skills or "css" in skills:
        careers.append("Web Developer")

    if "data" in skills or "data" in interest:
        careers.append("Data Analyst")

    if "design" in interest:
        careers.append("UI/UX Designer")

    if "communication" in skills:
        careers.append("Communication Specialist")

    # Career goal matching
    if "software" in goal or "developer" in goal:
        careers.append("Software Developer")

    # Remove duplicates
    return list(dict.fromkeys(careers))