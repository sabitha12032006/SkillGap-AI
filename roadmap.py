PROJECTS = {

    "Docker": {
        "week": 1,
        "topic": "Docker Fundamentals",
        "project": "Containerized Web Application"
    },

    "Microservices": {
        "week": 2,
        "topic": "Microservices Architecture",
        "project": "Microservices E-Commerce Platform"
    },

    "Spring Security": {
        "week": 1,
        "topic": "Spring Security & Authentication",
        "project": "Secure Java REST API"
    },

    "AWS": {
        "week": 3,
        "topic": "AWS Cloud Fundamentals",
        "project": "Deploy a Full Stack Application on AWS"
    },

    "Kubernetes": {
        "week": 4,
        "topic": "Kubernetes Basics",
        "project": "Kubernetes Deployment System"
    },

    "React": {
        "week": 2,
        "topic": "React Frontend Development",
        "project": "Interactive Job Portal"
    },

    "Python": {
        "week": 1,
        "topic": "Python Programming",
        "project": "Python Automation Dashboard"
    },

    "Java": {
        "week": 1,
        "topic": "Advanced Java",
        "project": "Java Employee Management System"
    },

    "MySQL": {
        "week": 2,
        "topic": "Advanced MySQL",
        "project": "Job Recruitment Database"
    },

    "REST APIs": {
        "week": 2,
        "topic": "REST API Development",
        "project": "Career Management REST API"
    },

    "JWT": {
        "week": 2,
        "topic": "JWT Authentication",
        "project": "Secure Authentication System"
    }
}


def generate_roadmap(gaps):

    roadmap = []

    for skill in gaps:

        if skill in PROJECTS:

            roadmap.append({
                "skill": skill,
                "week": PROJECTS[skill]["week"],
                "topic": PROJECTS[skill]["topic"],
                "project": PROJECTS[skill]["project"]
            })

    roadmap.sort(key=lambda x: x["week"])

    return roadmap


def recommend_project(gaps):

    gaps = set(gaps)

    if "Docker" in gaps and "Microservices" in gaps:

        return {
            "title": "Containerized Microservices E-Commerce Platform",
            "description":
                "Build an e-commerce application using Spring Boot microservices and Docker.",
            "skills": [
                "Spring Boot",
                "Microservices",
                "Docker",
                "REST APIs",
                "MySQL"
            ]
        }

    if "Spring Security" in gaps:

        return {
            "title": "Secure Java Banking API",
            "description":
                "Build a Spring Boot banking REST API with authentication and authorization.",
            "skills": [
                "Java",
                "Spring Boot",
                "Spring Security",
                "REST APIs",
                "JWT",
                "MySQL"
            ]
        }

    if "React" in gaps:

        return {
            "title": "AI-Powered Job Portal",
            "description":
                "Build a job portal using React with a backend REST API.",
            "skills": [
                "React",
                "REST APIs",
                "JavaScript",
                "MySQL"
            ]
        }

    if "AWS" in gaps:

        return {
            "title": "Cloud-Deployed Career Platform",
            "description":
                "Build and deploy a career management application using AWS.",
            "skills": [
                "AWS",
                "Docker",
                "REST APIs"
            ]
        }

    return {
        "title": "Career Skill Builder Project",
        "description":
            "Build a complete application combining the missing technical skills.",
        "skills": list(gaps)
    }