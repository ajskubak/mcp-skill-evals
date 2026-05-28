"""Adapter for an Anthropic Cookbook style classification skill.

Reference: https://github.com/anthropics/anthropic-cookbook

The classification skill takes a short input text and returns a label
(POSITIVE / NEGATIVE / NEUTRAL) and a confidence score. The adapter wraps
that contract so the eval harness can call it uniformly.
"""

from __future__ import annotations

from anthropic import Anthropic

from ..models import Fixture, SkillRun


def invoke(
    fixture: Fixture,
    *,
    model: str = "claude-sonnet-4-6",
    client: Anthropic | None = None,
) -> SkillRun:
    """Invoke the classification skill against a single fixture."""
    # TODO(phase-1):
    # 1. build system prompt: classify sentiment, return JSON: {label, confidence}
    # 2. client.messages.create(model=model, system=..., user=fixture.input.text)
    # 3. parse response.content[0].text as JSON -> output dict
    # 4. return SkillRun(fixture_id=fixture.id, skill="classification", output=..., model=model)
    raise NotImplementedError("classification.invoke: implement in phase 1")
