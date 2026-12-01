
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Float,
    DateTime,
    ForeignKey,
)

from .database import Base

from sqlalchemy.sql import func


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)

    is_active = Column(Integer, default=1, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )


class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True, index=True)

    # Owner of this candidate profile.
    # Nullable temporarily to preserve existing database records.
    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=True,
        index=True
    )

    name = Column(String(150))
    email = Column(String(150), index=True)
    phone = Column(String(30))

    education = Column(Text)
    skills = Column(Text)

    experience_years = Column(Float, default=0)

    preferred_roles = Column(Text)
    preferred_locations = Column(Text)

    resume_filename = Column(String(255))


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)

    job_id = Column(String(50), unique=True, index=True)

    title = Column(String(150))
    company = Column(String(150))

    location = Column(String(150))

    description = Column(Text)

    required_skills = Column(Text)

    experience_required = Column(Float, default=0)

    employment_type = Column(String(50))

    # Salary fields (in Lakhs Per Annum)
    salary_min_lpa = Column(Float, nullable=True)
    salary_max_lpa = Column(Float, nullable=True)
