import pytest
from pydantic import ValidationError

from ai_factory.models.assessment import IssueAssessment
from ai_factory.models.status import AssessmentStatus


def test_create_valid_assessment():
    assessment = IssueAssessment(
        status=AssessmentStatus.READY,
        score=90,
        reasoning="All required information is present.",
    )

    assert assessment.status == AssessmentStatus.READY
    assert assessment.score == 90
    assert assessment.missing_information == []
    assert assessment.clarification_questions == []


@pytest.mark.parametrize("score", [-1, 101])
def test_reject_score_out_of_range(score):
    with pytest.raises(ValidationError):
        IssueAssessment(
            status=AssessmentStatus.READY,
            score=score,
            reasoning="Test assessment.",
        )


def test_reject_invalid_status():
    with pytest.raises(ValidationError):
        IssueAssessment(
            status="IN_PROGRESS",
            score=50,
            reasoning="Test assessment.",
        )
