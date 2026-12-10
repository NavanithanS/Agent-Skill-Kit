"""Skill management commands - lint, profile, compile."""

import click
from pathlib import Path
from rich.console import Console
from rich.table import Table

from ask.utils.filesystem import get_skills_dir
from ask.utils.skill_registry import get_all_skills

console = Console()


@click.group()
def skill():
    """Skill management and optimization commands."""
    pass


@skill.command()
@click.option("--strict", is_flag=True, help="Treat warnings as errors")
@click.argument("skill_name", required=False)
def lint(strict: bool, skill_name: str):
    """
    Lint skill files for schema compliance and token limits.
    
    Checks:
    - Token count (≤500 OK, 501-700 warning, >700 error)
    - A rules section: <critical_constraints> block or '## Rules'
    - Verbose language patterns
    
    Examples:
        ask skill lint                    # Lint all skills
        ask skill lint ask-fastapi        # Lint specific skill
        ask skill lint --strict           # Fail on warnings
    """
    try:
        from ask.utils.token_analyzer import lint_skill, analyze_skill
    except ImportError:
        console.print("[yellow]Warning:[/yellow] tiktoken not installed. Run: pip install tiktoken")
        return

    skills_dir = get_skills_dir()

    if skill_name:
        # Find specific skill
        skill_path = None
        for skill_md in skills_dir.rglob("SKILL.md"):
            if skill_md.parent.name == skill_name:
                skill_path = skill_md
                break

        if not skill_path:
            console.print(f"[red]Error:[/red] skill not found: {skill_name}")
            raise SystemExit(1)
        
        passed, messages = lint_skill(skill_path, strict=strict)
        for msg in messages:
            console.print(msg)
        
        if not passed:
            raise SystemExit(1)
    else:
        # Lint all skills
        console.print("[dim]Linting all skills...[/dim]\n")
        
        all_passed = True
        total = 0
        failed = 0
        
        for skill_md in sorted(skills_dir.rglob("SKILL.md")):
            total += 1
            passed, messages = lint_skill(skill_md, strict=strict)
            
            if not passed:
                all_passed = False
                failed += 1
                console.print(f"  [red]✗[/red] {skill_md.parent.name}")
                for msg in messages:
                    console.print(f"    [dim]{msg}[/dim]")
            else:
                # Only show passing if verbose or has warnings
                analysis = analyze_skill(skill_md)
                if analysis.get("issues") or analysis.get("status") == "warning":
                    console.print(f"  [yellow]–[/yellow] {skill_md.parent.name}")
                    for msg in messages:
                        console.print(f"    [dim]{msg}[/dim]")

        console.print(f"\n[dim]{total - failed}/{total} passed[/dim]")

        if not all_passed:
            raise SystemExit(1)
        else:
            console.print("[green]✓[/green] All skills passed.")


@skill.command()
@click.option("--json", "as_json", is_flag=True, help="Output as JSON")
def profile(as_json: bool):
    """
    Generate token usage report for all skills.
    
    Shows token count, status, and distribution across all skills.
    Useful for identifying optimization targets.
    
    Examples:
        ask skill profile
        ask skill profile --json
    """
    try:
        from ask.utils.token_analyzer import generate_report
    except ImportError:
        console.print("[yellow]Warning:[/yellow] tiktoken not installed. Run: pip install tiktoken")
        return

    skills_dir = get_skills_dir()

    console.print("[bold]Token Usage Report[/bold]\n")
    
    report, summary = generate_report(skills_dir)
    
    if as_json:
        import json
        console.print(json.dumps(summary, indent=2, default=str))
    else:
        # Rich table output
        table = Table(title="Skill Token Analysis", show_header=True, header_style="bold", box=None)
        table.add_column("Category", style="dim", width=10)
        table.add_column("Skill", style="cyan", width=32)
        table.add_column("Tokens", justify="right", width=8)
        table.add_column("Status", width=8)
        
        for r in summary["results"]:
            status_style = {"ok": "green", "warning": "yellow", "error": "red"}[r["status"]]
            status_mark = {"ok": "✓", "warning": "–", "error": "✗"}[r["status"]]
            table.add_row(
                r["category"],
                r["name"],
                str(r["tokens"]),
                f"[{status_style}]{status_mark}[/{status_style}]"
            )

        console.print(table)
        console.print()
        console.print(f"[dim]{summary['total_skills']} skills · {summary['total_tokens']} tokens · avg {summary['average_tokens']}[/dim]")
        console.print(f"[dim][green]✓[/green] {summary['ok_count']} ok  [yellow]–[/yellow] {summary['warning_count']} warning  [red]✗[/red] {summary['error_count']} error[/dim]")


@skill.command()
@click.option("--output", "-o", default="skills/manifest.json", help="Output path")
def compile(output: str):
    """
    Compile skill metadata into manifest.json for routing.
    
    Generates a lightweight JSON file containing skill names,
    descriptions, and triggers for orchestrator routing.
    
    Examples:
        ask skill compile
        ask skill compile -o dist/manifest.json
    """
    import json
    
    skills = get_all_skills()
    
    if not skills:
        console.print("[dim]No skills found.[/dim]")
        return
    
    manifest = {
        "version": "2.0.0",
        "generated": __import__("datetime").datetime.now().isoformat(),
        "skills": []
    }
    
    for skill in skills:
        entry = {
            "name": skill.get("name"),
            "description": skill.get("description", ""),
            "category": Path(skill.get("_path", "")).parent.name,
            "agents": skill.get("agents", []),
            "version": skill.get("version", ""),
            "triggers": skill.get("triggers", []),
            "path": str(Path(skill.get("_path", "")).relative_to(get_skills_dir())) if skill.get("_path") else None,
        }
        manifest["skills"].append(entry)
    
    # Sort by name
    manifest["skills"].sort(key=lambda x: x["name"])
    
    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Keep the old timestamp when nothing else changed, so CI's
    # "manifest is up to date" diff only fails on real changes.
    if output_path.exists():
        try:
            previous = json.loads(output_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            previous = None
        if isinstance(previous, dict) and "generated" in previous:
            unchanged = {k: v for k, v in previous.items() if k != "generated"} == {
                k: v for k, v in manifest.items() if k != "generated"
            }
            if unchanged:
                manifest["generated"] = previous["generated"]

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    
    console.print(f"[green]✓[/green] Compiled {len(skills)} skills [dim]→ {output_path}[/dim]")
