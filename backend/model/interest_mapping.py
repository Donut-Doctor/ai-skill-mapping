# backend/model/interest_mapping.py
"""
Starter interest -> career weight mapping.
Keys: normalized interest phrases (lowercase).
Values: dict mapping career_name -> weight (0..1)
You should expand this dictionary to cover all careers in career_classes.joblib.
"""
interest_to_career = {
    "machine learning": {
        "ML Engineer": 1.0, "Data Scientist": 0.95, "Research Scientist": 0.8, "Data Analyst": 0.4, "Software Developer": 0.3
    },
    "deep learning": {
        "ML Engineer": 1.0, "Research Scientist": 0.95, "Data Scientist": 0.8
    },
    "data analysis": {
        "Data Analyst": 1.0, "Data Scientist": 0.8, "Business Analyst": 0.75
    },
    "data engineering": {
        "Data Engineer": 1.0, "Database Administrator": 0.7, "ETL Developer": 0.7
    },
    "web development": {
        "Frontend Developer": 1.0, "Full Stack Developer": 0.95, "Software Developer": 0.9
    },
    "frontend": {
        "Frontend Developer": 1.0, "UI/UX Designer": 0.6
    },
    "backend": {
        "Backend Developer": 1.0, "Full Stack Developer": 0.9, "Software Developer": 0.9
    },
    "cloud": {
        "Cloud Engineer": 1.0, "DevOps Engineer": 0.95, "Site Reliability Engineer": 0.85
    },
    "devops": {
        "DevOps Engineer": 1.0, "Site Reliability Engineer": 0.9, "Cloud Engineer": 0.8
    },
    "cybersecurity": {
        "Cybersecurity Analyst": 1.0, "Security Engineer": 0.95, "Network Engineer": 0.6
    },
    "databases": {
        "Database Administrator": 1.0, "Data Engineer": 0.8, "Backend Developer": 0.5
    },
    "product management": {
        "Product Manager": 1.0, "Business Analyst": 0.8
    },
    "ui/ux": {
        "UI/UX Designer": 1.0, "Frontend Developer": 0.6
    },
    "research": {
        "Research Scientist": 1.0, "ML Engineer": 0.7, "Data Scientist": 0.6
    },
    "automation": {
        "QA Engineer": 0.9, "DevOps Engineer": 0.85, "Software Developer": 0.6
    },
    "iot": {
        "IoT Developer": 1.0, "Embedded Systems Engineer": 1.0, "Data Engineer": 0.5
    },
    # add more interest keys here...
}
