from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, conint
import numpy as np

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

CAREER_SKILL_MAP = {
    "Software Developer": ["Programming_Score", "Problem_Solving_Score"],
    "Data Analyst": ["Data_Analysis_Score", "Programming_Score"],
    "Web Developer": ["Web_Development_Score", "Programming_Score"],
    "Cloud Engineer": ["Cloud_Computing_Score", "Database_Management_Score"],
    "ML Engineer": ["Machine_Learning_Score", "Programming_Score"],
    "Cybersecurity Analyst": ["Cybersecurity_Score", "Problem_Solving_Score"],
    "DevOps Engineer": ["Cloud_Computing_Score", "Programming_Score"],
    "Database Administrator": ["Database_Management_Score"],
    "AI Researcher": ["Machine_Learning_Score", "Data_Analysis_Score"],
    "Product Engineer": ["Programming_Score", "Written_Communication_Score"],
}

class InputData(BaseModel):
    Programming_Score: conint(ge=0, le=100)
    Data_Analysis_Score: conint(ge=0, le=100)
    Web_Development_Score: conint(ge=0, le=100)
    Database_Management_Score: conint(ge=0, le=100)
    Cloud_Computing_Score: conint(ge=0, le=100)
    Machine_Learning_Score: conint(ge=0, le=100)
    Cybersecurity_Score: conint(ge=0, le=100)
    Written_Communication_Score: conint(ge=0, le=100)
    Verbal_Communication_Score: conint(ge=0, le=100)
    Presentation_Skills_Score: conint(ge=0, le=100)
    Problem_Solving_Score: conint(ge=0, le=100)
    interests: list[str]

@app.post("/predict")
def predict(data: InputData):
    results = []

    interest_len = max(len(data.interests), 1)

    for career, skills in CAREER_SKILL_MAP.items():
        model_score = np.mean([getattr(data, s) for s in skills]) / 100

        interest_score = (
            sum(1 for i in data.interests if i.lower() in career.lower())
            / interest_len
        )

        final_score = (0.7 * model_score) + (0.3 * interest_score)

        results.append({
            "career": career,
            "model_score": round(model_score * 100, 2),
            "interest_score": round(interest_score * 100, 2),
            "final_score": round(final_score * 100, 2)
        })

    results.sort(key=lambda x: x["final_score"], reverse=True)
    return {"top5": results[:5]}
