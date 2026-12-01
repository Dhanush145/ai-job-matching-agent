
import json

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Candidate, Job , User
from app.api.auth import get_current_user
from app.services.skill_gap_service import analyze_skill_gaps
from app.services.learning_roadmap_service import generate_learning_roadmap


router = APIRouter(
    prefix="/api/learning-roadmap",
    tags=["Learning Roadmap"]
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
def get_learning_roadmap(
    candidate_id: int,
    total_weeks: int = Query(default=6, ge=2, le=12),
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

    # 5. Generate personalized learning roadmap
    roadmap = generate_learning_roadmap(
        candidate_skills=candidate_skills,
        missing_skills=analysis.get("missing_skills", []),
        jobs_analyzed=analysis.get("jobs_analyzed", 0),
        overall_skill_coverage_percentage=analysis.get(
            "overall_skill_coverage_percentage"
        ),
        total_weeks=total_weeks
    )

    # 6. Return roadmap
    return {
        "candidate_id": candidate.id,
        "candidate_name": candidate.name,
        **roadmap
    }
