import pytest
from pydantic import ValidationError

from ai_factory.models.assessment import IssueAssessment
from ai_factory.models.criterion import (
    CriterionEvaluation,
    CriterionName,
    CriterionStatus,
)
from ai_factory.models.status import AssessmentStatus


@pytest.fixture
def valid_criteria():
    return [
        CriterionEvaluation(
            name=CriterionName.OBJECTIVE,
            status=CriterionStatus.PRESENT,
            explanation="The objective is clear.",
        ),
        CriterionEvaluation(
            name=CriterionName.CONTEXT,
            status=CriterionStatus.NOT_APPLICABLE,
            explanation="No additional context is needed.",
        ),
        CriterionEvaluation(
            name=CriterionName.EXPECTED_BEHAVIOR,
            status=CriterionStatus.PRESENT,
            explanation="The expected behavior is clear.",
        ),
        CriterionEvaluation(
            name=CriterionName.ACCEPTANCE_CRITERIA,
            status=CriterionStatus.PRESENT,
            explanation="Acceptance criteria are defined.",
        ),
        CriterionEvaluation(
            name=CriterionName.CONSTRAINTS,
            status=CriterionStatus.NOT_APPLICABLE,
            explanation="No additional constraints apply.",
        ),
    ]


def test_create_valid_assessment(valid_criteria):
    assessment = IssueAssessment(
        status=AssessmentStatus.READY,
        score=90,
        criteria=valid_criteria,
        reasoning="All required information is present.",
    )

    assert assessment.status == AssessmentStatus.READY
    assert assessment.score == 90
    assert len(assessment.criteria) == 5
    assert assessment.missing_information == []
    assert assessment.clarification_questions == []


@pytest.mark.parametrize("score", [-1, 101])
def test_reject_score_out_of_range(score, valid_criteria):
    with pytest.raises(ValidationError):
        IssueAssessment(
            status=AssessmentStatus.READY,
            score=score,
            criteria=valid_criteria,
            reasoning="Test assessment.",
        )


def test_reject_invalid_status(valid_criteria):
    with pytest.raises(ValidationError):
        IssueAssessment(
            status="IN_PROGRESS",
            score=50,
            criteria=valid_criteria,
            reasoning="Test assessment.",
        )


def test_reject_missing_criteria():
    with pytest.raises(ValidationError):
        IssueAssessment(
            status=AssessmentStatus.READY,
            score=90,
            reasoning="Test assessment.",
        )


def test_reject_missing_criterion(valid_criteria):
    with pytest.raises(ValidationError):
        IssueAssessment(
            status=AssessmentStatus.READY,
            score=90,
            criteria=valid_criteria[:-1],
            reasoning="Test assessment.",
        )


def test_reject_duplicate_criterion(valid_criteria):
    duplicate_criteria = valid_criteria.copy()
    duplicate_criteria[-1] = valid_criteria[0]

    with pytest.raises(ValidationError):
        IssueAssessment(
            status=AssessmentStatus.READY,
            score=90,
            criteria=duplicate_criteria,
            reasoning="Test assessment.",
        )


def test_reject_extra_criterion(valid_criteria):
    extra_criteria = valid_criteria + [valid_criteria[0]]

    with pytest.raises(ValidationError):
        IssueAssessment(
            status=AssessmentStatus.READY,
            score=90,
            criteria=extra_criteria,
            reasoning="Test assessment.",
        )
