"""Claude-as-judge scoring with prompt caching.

The judge takes a Fixture, the SkillRun output, and the rubric prompt;
asks Claude to score each rubric item on a 0.0-1.0 scale with a one-line
justification; aggregates into a Score.

Prompt caching strategy (Phase 1):
- The rubric prompt (prompts/judge-rubric.md) is loaded once and passed as a
  cached system message so repeated fixture scoring reuses the same prefix.
- The fixture-specific content (expected output + actual output + rubric items)
  is the per-call variable suffix.
"""

from __future__ import annotations

from anthropic import Anthropic

from .models import Fixture, Score, SkillRun


def score(
    fixture: Fixture,
    run: SkillRun,
    *,
    model: str = "claude-sonnet-4-6",
    client: Anthropic | None = None,
) -> Score:
    """Score a SkillRun against its Fixture's rubric via Claude-as-judge."""
    # TODO(phase-1):
    # 1. Build messages: system=cached rubric prompt, user=fixture+run JSON
    # 2. client.messages.create(model=model, ...) with cache_control on the rubric block
    # 3. Parse JSON response into list[RubricItemScore]
    # 4. Weighted-average → overall_score; pass iff all item scores >= their thresholds
    raise NotImplementedError("judge.score: implement in phase 1")
