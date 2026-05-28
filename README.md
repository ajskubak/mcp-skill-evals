# mcp-skill-evals

> A regression-detection harness for agent skills built on the Anthropic Python SDK.

[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## What it does

Runs an agent skill against a held-out set of fixtures, scores the outputs via Claude-as-judge with a `pydantic`-defined rubric, and emits a pass/fail report. CI integration lets you catch quality regressions when models are upgraded or skill prompts change.

## Status

**Phase 0 scaffold (2026-05-28).** Project skeleton in place; `classification` skill adapter is the first target (driven by examples from [`anthropic-cookbook`](https://github.com/anthropics/anthropic-cookbook)). Phase 1 wires `judge.py` + `runner.py` and proves the end-to-end loop. See `ROADMAP.md` (forthcoming) for the rest.

## Quickstart

```bash
git clone https://github.com/ajskubak/mcp-skill-evals.git
cd mcp-skill-evals
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env  # add your ANTHROPIC_API_KEY
mcp-skill-evals run classification
```

## Why this matters

Anthropic's *Strengthening Red Teams: A Modular Scaffold for Control Evaluations* frames evaluation infrastructure as the modular scaffold that lets you stress-test agent behavior empirically. This project is a small, opinionated take on the same shape of problem — focus on a single regression-detection signal (per-fixture pass/fail), make it cheap to add fixtures, and make CI fail loudly when a skill regresses.

The harness is deliberately model-agnostic: bump the `--model` flag and re-run to compare skill quality across Claude versions, or drop in a different LLM client.

## Architecture

```
src/mcp_skill_evals/
  cli.py        # typer CLI
  models.py     # pydantic: Fixture, RubricItem, SkillRun, Score
  judge.py      # Claude-as-judge w/ prompt caching
  runner.py     # orchestration: load fixtures → invoke skill → score
  skills/
    classification.py  # adapter for Anthropic Cookbook classification example
fixtures/
  classification/      # held-out evaluation inputs
prompts/
  judge-rubric.md      # the rubric prompt the judge uses
```

## Roadmap

- [x] Phase 0 — scaffold (this commit)
- [ ] Phase 1 — `classification` skill end-to-end (5 fixtures, judge, CLI prints scores)
- [ ] Phase 2 — CI workflow, polish, README essay expansion
- [ ] Phase 3 — additional skills: tool-use evaluation against a public MCP server (red-team-flavored)

## License

MIT
