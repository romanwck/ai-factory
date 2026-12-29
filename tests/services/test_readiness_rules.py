import pytest

from ai_factory.models.assessment import IssueAssessment
from ai_factory.models.criterion import (
    CriterionEvaluation,
    CriterionName,
    CriterionStatus,
)
from ai_factory.models.status import AssessmentStatus
from ai_factory.services.readiness_rules import (
    validate_assessment,
    validate_criterion_statuses,
)


@pytest.fixture
def valid_criteria():
    return {
        CriterionName.OBJECTIVE: CriterionStatus.PRESENT,
        CriterionName.CONTEXT: CriterionStatus.NOT_APPLICABLE,
        CriterionName.EXPECTED_BEHAVIOR: CriterionStatus.PRESENT,
        CriterionName.ACCEPTANCE_CRITERIA: CriterionStatus.PRESENT,
        CriterionName.CONSTRAINTS: CriterionStatus.NOT_APPLICABLE,
    }


@pytest.fixture
def valid_assessment(valid_criteria):
    criteria = [
        CriterionEvaluation(
            name=name,
            status=status,
            explanation="The criterion was evaluated.",
        )
        for name, status in valid_criteria.items()
    ]

    return IssueAssessment(
        status=AssessmentStatus.READY,
        score=100,
        criteria=criteria,
        reasoning="All mandatory criteria are present.",
    )


def test_all_valid_criteria(valid_criteria):
    errors = validate_criterion_statuses(valid_criteria)

    assert errors == []


@pytest.mark.parametrize(
    "criterion",
    [
        CriterionName.OBJECTIVE,
        CriterionName.EXPECTED_BEHAVIOR,
        CriterionName.ACCEPTANCE_CRITERIA,
    ],
)
@pytest.mark.parametrize(
    "status", [CriterionStatus.MISSING, CriterionStatus.NOT_APPLICABLE]
)
def test_reject_invalid_mandatory_criterion(valid_criteria, criterion, status):
    valid_criteria[criterion] = status

    errors = validate_criterion_statuses(valid_criteria)

    assert len(errors) == 1
    assert f"{criterion.value} must be PRESENT." in errors


@pytest.mark.parametrize(
    "criterion",
    [CriterionName.CONTEXT, CriterionName.CONSTRAINTS],
)
def test_reject_missing_conditional_criterion(valid_criteria, criterion):
    valid_criteria[criterion] = CriterionStatus.MISSING

    errors = validate_criterion_statuses(valid_criteria)

    assert len(errors) == 1
    assert f"{criterion.value} cannot be MISSING." in errors


def test_accept_valid_ready_assessment(valid_assessment):
    errors = validate_assessment(valid_assessment)

    assert errors == []


def test_reject_ready_assessment_with_missing_mandatory_criterion(
    valid_assessment,
):
    valid_assessment.criteria[0].status = CriterionStatus.MISSING

    errors = validate_assessment(valid_assessment)

    assert len(errors) == 2
    assert any("must be PRESENT" in error for error in errors)
    assert any("status must be NEEDS_INFO" in error for error in errors)


def test_accept_needs_info_assessment(valid_assessment):
    valid_assessment.criteria[0].status = CriterionStatus.MISSING
    valid_assessment.status = AssessmentStatus.NEEDS_INFO

    errors = validate_assessment(valid_assessment)

    assert len(errors) == 1
    assert "OBJECTIVE must be PRESENT." in errors


def test_reject_needs_info_assessment_with_valid_criteria(valid_assessment):
    valid_assessment.status = AssessmentStatus.NEEDS_INFO

    errors = validate_assessment(valid_assessment)

    assert len(errors) == 1
    assert "status must be READY" in errors[0]
