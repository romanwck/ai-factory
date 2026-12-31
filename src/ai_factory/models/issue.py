from pydantic import BaseModel, Field


class GitHubIssue(BaseModel):
    number: int = Field(gt=0)
    title: str = Field(min_length=1)
    body: str | None = None
    labels: list[str] = Field(default_factory=list)
