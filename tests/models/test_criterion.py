import pytest
from pydantic import ValidationError

from ai_factory.models.criterion import (
    CriterionEvaluation,
    CriterionName,
    CriterionStatus,
)


def test_create_valid_criterion_evaluation():
    evaluation = CriterionEvaluation(
        name=CriterionName.OBJECTIVE,
        status=CriterionStatus.PRESENT,
        explanation="The objective is clearly defined.",
    )

    assert evaluation.name == CriterionName.OBJECTIVE
    assert evaluation.status == CriterionStatus.PRESENT
    assert evaluation.explanation == "The objective is clearly defined."


@pytest.mark.parametrize(
    "status",
    [
        CriterionStatus.PRESENT,
        CriterionStatus.MISSING,
        CriterionStatus.NOT_APPLICABLE,
    ],
)
def test_accept_all_criterion_statuses(status):
    evaluation = CriterionEvaluation(
        name=CriterionName.CONTEXT,
        status=status,
        explanation="Test explanation.",
    )

    assert evaluation.status == status


def test_reject_invalid_criterion_name():
    with pytest.raises(ValidationError):
        CriterionEvaluation(
            name="UNKNOWN",
            status=CriterionStatus.PRESENT,
            explanation="Test explanation.",
        )


def test_reject_invalid_criterion_status():
    with pytest.raises(ValidationError):
        CriterionEvaluation(
            name=CriterionName.OBJECTIVE,
            status="INVALID",
            explanation="Test explanation.",
        )
