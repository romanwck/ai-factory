from pydantic import BaseModel, Field

from ai_factory.models.status import AssessmentStatus


class IssueAssessment(BaseModel):
    status: AssessmentStatus
    score: int = Field(ge=0, le=100)
    missing_information: list[str] = Field(default_factory=list)
    clarification_questions: list[str] = Field(default_factory=list)
    reasoning: str
