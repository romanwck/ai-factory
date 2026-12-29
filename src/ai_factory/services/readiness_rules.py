from ai_factory.models.assessment import IssueAssessment
from ai_factory.models.criterion import CriterionName, CriterionStatus
from ai_factory.models.status import AssessmentStatus

MANDATORY_CRITERIA = {
    CriterionName.OBJECTIVE,
    CriterionName.EXPECTED_BEHAVIOR,
    CriterionName.ACCEPTANCE_CRITERIA,
}

CONDITIONAL_CRITERIA = {CriterionName.CONTEXT, CriterionName.CONSTRAINTS}


def validate_criterion_statuses(
    criteria: dict[CriterionName, CriterionStatus],
) -> list[str]:
    errors = []

    for criterion in MANDATORY_CRITERIA:
        if criteria[criterion] != CriterionStatus.PRESENT:
            errors.append(f"{criterion.value} must be PRESENT.")

    for criterion in CONDITIONAL_CRITERIA:
        if criteria[criterion] == CriterionStatus.MISSING:
            errors.append(f"{criterion.value} cannot be MISSING.")

    return errors


def validate_assessment(assessment: IssueAssessment) -> list[str]:
    criteria = {criterion.name: criterion.status for criterion in assessment.criteria}

    errors = validate_criterion_statuses(criteria)

    expected_status = AssessmentStatus.NEEDS_INFO if errors else AssessmentStatus.READY

    if assessment.status != expected_status:
        errors.append(
            f"Assessment status must be {expected_status.value} "
            "based on the criterion evaluations."
        )

    return errors
