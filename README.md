# AI Factory

An open-source learning and portfolio project exploring agentic software engineering workflows.

## Project Goal

AI Factory aims to build a simple agentic workflow that evaluates whether a GitHub issue contains sufficient information to be handed over to a coding agent.

## Current MVP: GitHub Issue Triage Agent

The first milestone focuses on assessing GitHub issues against five criteria:

- Objective
- Context
- Expected Behavior
- Acceptance Criteria
- Constraints

The agent produces a structured assessment:

- `READY` — The issue contains sufficient information for implementation.
- `NEEDS_INFO` — Additional information is required.

For issues that need more information, the assessment identifies missing details and suggests clarification questions.

## Planned Technology Stack

- Python 3.13
- uv
- LangGraph
- Pydantic
- Cloudflare Workers AI
- GitHub API
- pytest
- Ruff
- GitHub Actions

## Development Principles

- Open-source technologies
- Local-first development
- Free-tier cloud services only
- Explicit cost controls
- Human oversight
- Reproducible development environment

## Project Status

Early development. The initial project foundation is being established.

## License

TBD
