import json

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Candidate, Job , User
from app.api.auth import get_current_user
from app.services.skill_gap_service import analyze_skill_gaps


router = APIRouter(
    prefix="/api/skill-gap",
    tags=["Skill Gap Analysis"]
)


def parse_json_list(value):
    """Convert a JSON string stored in SQLite into a Python list."""
    if not value:
        return []

    try:
        result = json.loads(value)

        if isinstance(result, list):
            return result

        return []

    except (json.JSONDecodeError, TypeError):
        return []


@router.get("/{candidate_id}")
def get_skill_gap_analysis(
    candidate_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # 1. Retrieve candidate
    candidate = db.query(Candidate).filter(
        Candidate.id == candidate_id,
        Candidate.user_id == current_user.id
    ).first()

    if not candidate:
        raise HTTPException(
            status_code=404,
            detail="Candidate not found."
        )

    # 2. Retrieve candidate skills
    candidate_skills = parse_json_list(candidate.skills)

    # 3. Retrieve jobs
    db_jobs = db.query(Job).all()

    jobs = []

    for job in db_jobs:
        jobs.append({
            "job_id": job.job_id,
            "title": job.title,
            "company": job.company,
            "required_skills": parse_json_list(
                job.required_skills
            )
        })

    # 4. Perform skill gap analysis
    analysis = analyze_skill_gaps(
        candidate_skills=candidate_skills,
        jobs=jobs
    )

    # 5. Return results
    return {
        "candidate_id": candidate.id,
        "candidate_name": candidate.name,
        **analysis
    }