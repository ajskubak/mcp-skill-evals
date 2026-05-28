"""pydantic data models for fixtures, rubrics, and scoring."""

from __future__ import annotations

from pydantic import BaseModel, Field


class RubricItem(BaseModel):
    """A single scoring criterion for an output."""

    name: str
    description: str
    weight: float = 1.0
    pass_threshold: float = 0.5  # Claude-as-judge returns 0.0-1.0; >= passes


class Fixture(BaseModel):
    """A single eval fixture: input + expected output for a skill."""

    id: str
    description: str
    skill: str
    input: dict
    expected: dict
    rubric_items: list[RubricItem] = Field(default_factory=list)


class SkillRun(BaseModel):
    """The result of invoking a skill against a fixture."""

    fixture_id: str
    skill: str
    output: dict
    model: str
    error: str | None = None


class RubricItemScore(BaseModel):
    """Per-criterion score from the judge."""

    item: RubricItem
    score: float = Field(ge=0.0, le=1.0)
    justification: str


class Score(BaseModel):
    """Aggregated score for a single SkillRun."""

    run: SkillRun
    item_scores: list[RubricItemScore]
    overall_pass: bool
    overall_score: float = Field(ge=0.0, le=1.0)
