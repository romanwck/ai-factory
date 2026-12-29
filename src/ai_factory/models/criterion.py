from enum import StrEnum

from pydantic import BaseModel


class CriterionName(StrEnum):
    OBJECTIVE = "OBJECTIVE"
    CONTEXT = "CONTEXT"
    EXPECTED_BEHAVIOR = "EXPECTED_BEHAVIOR"
    ACCEPTANCE_CRITERIA = "ACCEPTANCE_CRITERIA"
    CONSTRAINTS = "CONSTRAINTS"


class CriterionStatus(StrEnum):
    PRESENT = "PRESENT"
    MISSING = "MISSING"
    NOT_APPLICABLE = "NOT_APPLICABLE"


class CriterionEvaluation(BaseModel):
    name: CriterionName
    status: CriterionStatus
    explanation: str
