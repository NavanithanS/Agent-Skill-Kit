from ask.cli import main

def test_cli_version(runner):
    result = runner.invoke(main, ["--version"])
    assert result.exit_code == 0
    assert "ask" in result.output

def test_list_skills_help(runner):
    result = runner.invoke(main, ["list", "--help"])
    assert result.exit_code == 0

def test_remove_help(runner):
    result = runner.invoke(main, ["remove", "--help"])
    assert result.exit_code == 0
    assert "Remove a skill" in result.output


def test_skill_compile_keeps_timestamp_when_unchanged(runner, tmp_path, monkeypatch):
    import json
    import ask.commands.skill as skill_cmd

    skills_dir = tmp_path / "skills"
    skill_path = skills_dir / "coding" / "demo-skill"
    skill_path.mkdir(parents=True)
    skills = [{"name": "demo-skill", "description": "Demo", "_path": str(skill_path)}]
    monkeypatch.setattr(skill_cmd, "get_all_skills", lambda: skills)
    monkeypatch.setattr(skill_cmd, "get_skills_dir", lambda: skills_dir)

    out = tmp_path / "manifest.json"
    assert runner.invoke(main, ["skill", "compile", "-o", str(out)]).exit_code == 0
    data = json.loads(out.read_text())
    data["generated"] = "2000-01-01T00:00:00"
    out.write_text(json.dumps(data, indent=2))

    # Same skills: the old timestamp is kept.
    assert runner.invoke(main, ["skill", "compile", "-o", str(out)]).exit_code == 0
    assert json.loads(out.read_text())["generated"] == "2000-01-01T00:00:00"

    # Changed skills: a new timestamp is written.
    skills[0]["description"] = "Changed"
    assert runner.invoke(main, ["skill", "compile", "-o", str(out)]).exit_code == 0
    assert json.loads(out.read_text())["generated"] != "2000-01-01T00:00:00"
