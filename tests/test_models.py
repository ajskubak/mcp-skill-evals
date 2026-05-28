"""Smoke tests for pydantic models."""

import pytest
from pydantic import ValidationError

from mcp_skill_evals.models import Fixture, RubricItem, RubricItemScore


def test_fixture_validates() -> None:
    f = Fixture(
        id="t1",
        description="test",
        skill="classification",
        input={"text": "hi"},
        expected={"label": "POSITIVE"},
        rubric_items=[RubricItem(name="x", description="y")],
    )
    assert f.skill == "classification"
    assert len(f.rubric_items) == 1


def test_rubric_item_defaults() -> None:
    r = RubricItem(name="x", description="y")
    assert r.weight == 1.0
    assert r.pass_threshold == 0.5


def test_rubric_item_score_rejects_negative() -> None:
    with pytest.raises(ValidationError):
        RubricItemScore(
            item=RubricItem(name="x", description="y"),
            score=-0.1,
            justification="bad",
        )


def test_rubric_item_score_rejects_over_one() -> None:
    with pytest.raises(ValidationError):
        RubricItemScore(
            item=RubricItem(name="x", description="y"),
            score=1.5,
            justification="bad",
        )
