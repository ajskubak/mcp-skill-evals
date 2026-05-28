"""Orchestration: load fixtures → invoke skill → score → aggregate."""

from __future__ import annotations

import json
from pathlib import Path

from .models import Fixture, Score


def load_fixtures(skill: str, fixtures_root: Path) -> list[Fixture]:
    """Load all JSON fixtures for a skill from the fixtures directory."""
    skill_dir = fixtures_root / skill
    if not skill_dir.is_dir():
        raise ValueError(f"No fixtures directory found for skill {skill!r}")
    fixtures: list[Fixture] = []
    for path in sorted(skill_dir.glob("*.json")):
        data = json.loads(path.read_text())
        fixtures.append(Fixture.model_validate(data))
    return fixtures


def run_skill_against_fixtures(
    skill: str,
    fixtures: list[Fixture],
    *,
    model: str = "claude-sonnet-4-6",
    judge_model: str = "claude-sonnet-4-6",
) -> list[Score]:
    """Run the named skill against each fixture, return per-run scores."""
    # TODO(phase-1):
    # 1. dynamic dispatch to skills/<skill>.invoke(fixture, model=model)
    # 2. for each SkillRun, call judge.score(fixture, run, model=judge_model)
    # 3. collect Scores; caller renders / exits nonzero on any pass=False
    raise NotImplementedError("runner: implement in phase 1")
