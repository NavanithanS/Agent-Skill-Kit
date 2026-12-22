---
name: ask-add-agent
description: Add support for new AI editors to Agent Skill Kit.
triggers: ["add agent support", "create adapter", "register new tool", "extend skill kit"]
---

<critical_constraints>
- Scaffold with `ask add-agent <name> --local-path <path> --global-path <path>`. It writes `agents/<name>/adapter.py` after a confirmation prompt.
- Name the class `<Name>Adapter` (`claude_code` → `ClaudeCodeAdapter`) and inherit from `BaseAdapter`, because `get_adapter()` finds it by that name.
- Do not edit `filesystem.py` or `copy.py`: ASK finds agents by scanning `agents/*/adapter.py`.
</critical_constraints>

<workflow>
1. Research: find the agent's local path, global path and file format.
2. Scaffold: run `ask add-agent`.
3. Check `target_dir` in the new adapter against the real paths, including the leading dot.
4. Implement `get_target_path()` and `transform()`. The scaffold writes `<skill>.md`; for agents that use skill folders, return `<skill>/SKILL.md`.
5. Implement `install_resources()` if the agent can use `scripts/` and other skill files. `agents/claude/adapter.py` is an example.
6. Add the agent to `agents:` in the `skill.yaml` of each skill that supports it. `ask copy <agent> --all` skips the others.
7. Document: update the supported agents table in README.md.
8. Test: `ask copy <agent> --skill ask-bug-finder`.
</workflow>

<adapter_template>
```python
from pathlib import Path
from typing import Dict
from agents.base import BaseAdapter, render_frontmatter, strip_frontmatter
from ask.utils.skill_registry import get_skill_readme

class ExampleAdapter(BaseAdapter):
    def __init__(self, use_global: bool = False):
        root = Path.home() if use_global else Path.cwd()
        self.target_dir = root / ".example" / "skills"

    def get_target_path(self, skill: Dict, name: str = None) -> Path:
        return self.target_dir / (name or skill["name"]) / "SKILL.md"

    def transform(self, skill: Dict) -> str:
        body = strip_frontmatter(get_skill_readme(skill) or "")
        return f"{render_frontmatter(skill)}\n{body}\n"
```
</adapter_template>
