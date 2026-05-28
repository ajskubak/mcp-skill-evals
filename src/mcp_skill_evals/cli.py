"""mcp-skill-evals CLI."""

from pathlib import Path

import typer
from rich.console import Console

app = typer.Typer(
    help="Regression-detection harness for agent skills.",
    no_args_is_help=True,
)
console = Console()


@app.command()
def run(
    skill: str = typer.Argument(..., help="Skill to evaluate (e.g., 'classification')."),
    fixtures_dir: Path = typer.Option(
        Path("fixtures"), "--fixtures", "-f", help="Root directory containing fixtures."
    ),
    model: str = typer.Option(
        "claude-sonnet-4-6", "--model", "-m", help="Model ID for the skill under test."
    ),
    judge_model: str = typer.Option(
        "claude-sonnet-4-6", "--judge-model", help="Model ID for Claude-as-judge."
    ),
) -> None:
    """Run a skill against its fixtures and print scores."""
    # TODO(phase-1): load fixtures via runner.load_fixtures, dispatch to skill adapter,
    # score each run via judge.score, render a rich table of pass/fail per fixture,
    # exit nonzero if any fixture fails.
    console.print(
        f"[yellow]TODO[/]: run [bold]{skill}[/] against [cyan]{fixtures_dir}[/] "
        f"on [magenta]{model}[/] (judge: [magenta]{judge_model}[/])"
    )


@app.command("list")
def list_skills(
    skills_root: Path = typer.Option(
        Path(__file__).parent / "skills",
        "--skills-root",
        help="Directory containing skill adapter modules.",
    ),
) -> None:
    """List available skills."""
    # TODO(phase-1): introspect skill modules and print metadata (description, fixture count).
    for p in sorted(skills_root.glob("*.py")):
        if p.stem.startswith("_"):
            continue
        console.print(p.stem)


if __name__ == "__main__":
    app()
