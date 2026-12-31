import pytest
from pydantic import ValidationError

from ai_factory.models.issue import GitHubIssue


def test_create_valid_github_issue():
    issue = GitHubIssue(
        number=42,
        title="Add user authentication",
        body="Implement login and logout functionality.",
        labels=["enhancement", "good first issue"],
    )

    assert issue.number == 42
    assert issue.title == "Add user authentication"
    assert issue.body == "Implement login and logout functionality."
    assert issue.labels == ["enhancement", "good first issue"]


def test_create_github_issue_without_optional_fields():
    issue = GitHubIssue(
        number=43,
        title="Fix navigation bug",
    )

    assert issue.number == 43
    assert issue.title == "Fix navigation bug"
    assert issue.body is None
    assert issue.labels == []


@pytest.mark.parametrize("number", [0, -1, -42])
def test_reject_invalid_issue_number(number):
    with pytest.raises(ValidationError):
        GitHubIssue(
            number=number,
            title="Fix navigation bug",
        )


def test_reject_empty_title():
    with pytest.raises(ValidationError):
        GitHubIssue(
            number=44,
            title="",
        )
