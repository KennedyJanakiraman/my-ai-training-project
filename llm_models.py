from typing import List
from pydantic import BaseModel, Field


class Employee(BaseModel):
    name: str = Field(..., description="Employee name")
    designation: str = Field(..., description="Job title")
    experience_years: int = Field(
        ...,
        ge=0,
        description="Years of experience"
    )
    skills: List[str]


class Project(BaseModel):
    name: str
    technology: List[str]
    budget: float
    duration_months: int