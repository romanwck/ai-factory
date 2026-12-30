from enum import StrEnum

from pydantic import BaseModel, Field, model_validator

from ai_factory.models.criterion import CriterionEvaluation, CriterionName


class AssessmentStatus(StrEnum):
    READY = "READY"
    NEEDS_INFO = "NEEDS_INFO"


class IssueAssessment(BaseModel):
    status: AssessmentStatus
    score: int = Field(ge=0, le=100)
    criteria: list[CriterionEvaluation]
    missing_information: list[str] = Field(default_factory=list)
    clarification_questions: list[str] = Field(default_factory=list)
    reasoning: str

    @model_validator(mode="after")
    def validate_criteria(self):
        actual_criteria = {criterion.name for criterion in self.criteria}
        expected_criteria = set(CriterionName)

        if actual_criteria != expected_criteria:
            raise ValueError(
                "Assessment must contain exactly one evaluation "
                "for each of the five criteria."
            )

        if len(self.criteria) != len(expected_criteria):
            raise ValueError("Duplicate criterion evaluations are not allowed.")

        return self
