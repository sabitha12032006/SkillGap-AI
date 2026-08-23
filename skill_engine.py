# ==========================================
# SKILLS DATABASE
# ==========================================

SKILLS = [

    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript",

    "React",
    "HTML",
    "CSS",

    "SQL",
    "MySQL",

    "REST APIs",
    "API",

    "Docker",
    "Kubernetes",

    "Microservices",

    "Spring Boot",
    "Spring Security",

    "JWT",

    "AWS",
    "Azure",
    "Google Cloud",

    "Git",
    "GitHub",

    "Machine Learning",
    "Deep Learning",

    "Artificial Intelligence",
    "AI",

    "Data Science",

    "Pandas",
    "NumPy",

    "TensorFlow",
    "PyTorch",

    "MongoDB",

    "Linux",

    "Agile",
    "DevOps"
]


# ==========================================
# EXTRACT SKILLS
# ==========================================

def extract_skills(text):

    text = text.lower()

    detected_skills = []


    for skill in SKILLS:

        skill_lower = skill.lower()


        if skill_lower in text:

            detected_skills.append(skill)


    return detected_skills


# ==========================================
# CALCULATE MATCH
# ==========================================

def calculate_match(
    resume_skills,
    job_skills
):

    if not job_skills:

        return 0


    resume_set = set(
        skill.lower()
        for skill in resume_skills
    )


    job_set = set(
        skill.lower()
        for skill in job_skills
    )


    matched = resume_set.intersection(
        job_set
    )


    score = (
        len(matched)
        /
        len(job_set)
    ) * 100


    return round(score)


# ==========================================
# FIND STRONG SKILLS
# ==========================================

def find_strong_skills(
    resume_skills,
    job_skills
):

    resume_set = set(
        skill.lower()
        for skill in resume_skills
    )


    strong_skills = []


    for skill in job_skills:

        if skill.lower() in resume_set:

            strong_skills.append(skill)


    return strong_skills


# ==========================================
# FIND SKILL GAPS
# ==========================================

def find_skill_gaps(
    resume_skills,
    job_skills
):

    resume_set = set(
        skill.lower()
        for skill in resume_skills
    )


    gaps = []


    for skill in job_skills:

        if skill.lower() not in resume_set:

            gaps.append(skill)


    return gaps