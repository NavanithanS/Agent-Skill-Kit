---
title: Add Agent
description: How to add support for new AI code editors to Agent Skill Kit. For Codex, Gemini CLI, Claude Code, Antigravity and Cursor.
---

# Add Agent

How to add support for new AI code editors to Agent Skill Kit.

## Quick Start (CLI)

Use the `ask add-agent` command to automatically scaffold a new agent:

```bash
# Interactive mode
ask add-agent cursor

# With explicit paths
ask add-agent windsurf --local-path .windsurf/rules --global-path ~/.windsurf/rules
```

This creates the adapter file at `agents/<name>/adapter.py`. No registration step is needed: ASK finds agents by scanning `agents/` for `adapter.py` files.

Check `target_dir` in the generated adapter against the agent's real paths, including the leading dot.

## Manual Process

### What to Look For

- **Local path**: Project-specific location (usually `.agent-name/`)
- **Global path**: User-wide location (usually `~/.agent-name/`)
- **File format**: Markdown, YAML frontmatter, JSON, etc.
- **File structure**: Single file vs folder with SKILL.md

## Step 2: Create the Adapter

Create a new file at `agents/<agent-name>/adapter.py`:

```python
"""<Agent> adapter - transforms skills for <Agent>."""

from pathlib import Path
from typing import Dict

from agents.base import BaseAdapter
from ask.utils.skill_registry import get_skill_readme


class <Agent>Adapter(BaseAdapter):
    """Adapter for <Agent> format.
    
    Paths:
    - Local: .<agent>/skills/<skill-name>/SKILL.md
    - Global: ~/.<agent>/skills/<skill-name>/SKILL.md
    """
    
    def __init__(self, use_global: bool = False):
        if use_global:
            self.target_dir = Path.home() / ".<agent>" / "skills"
        else:
            self.target_dir = Path.cwd() / ".<agent>" / "skills"
    
    def get_target_path(self, skill: Dict, name: str = None) -> Path:
        """Get the target path for a skill."""
        skill_name = name or skill.get("name", "unknown")
        # Adjust based on agent's format:
        # For folder-based: return self.target_dir / skill_name / "SKILL.md"
        # For file-based:   return self.target_dir / f"{skill_name}.md"
        return self.target_dir / skill_name / "SKILL.md"
    
    def transform(self, skill: Dict) -> str:
        """Transform skill to agent's format."""
        name = skill.get("name", "Unknown")
        description = skill.get("description", "")
        readme = get_skill_readme(skill) or ""
        
        # Adjust format based on agent requirements:
        # - YAML frontmatter for Gemini/Antigravity style
        # - Plain markdown for Codex/Claude style
        
        content = f"""---
name: {name}
description: {description}
---

{readme}
"""
        return content
```

## Step 3: List the Agent in Skills

`get_adapter()` in `ask/utils/filesystem.py` imports `agents/<agent>/adapter.py` and expects a class named `<Agent>Adapter`, so there is nothing to register.

Add the agent to the `agents:` list in the `skill.yaml` of each skill that supports it. `ask copy <agent> --all` copies only the skills that list the agent.

## Step 4: Update Documentation

Update `README.md` to include the new agent in the Supported Agents table.

## Step 5: Test

```bash
# Verify the agent appears in copy command
ask copy <agent> --skill ask-bug-finder

# The preview should show correct paths
# Choose local or global and verify the file is created
```

## Example: Adding Cursor

### 1. Research
Cursor uses `.cursorrules` file for project rules and `~/.cursor/rules/` for global.

### 2. Create Adapter

```python
# agents/cursor/adapter.py
class CursorAdapter(BaseAdapter):
    def __init__(self, use_global: bool = False):
        if use_global:
            self.target_dir = Path.home() / ".cursor" / "rules"
        else:
            self.target_dir = Path.cwd() / ".cursor" / "rules"
    
    def get_target_path(self, skill: Dict, name: str = None) -> Path:
        skill_name = name or skill.get("name", "unknown")
        return self.target_dir / f"{skill_name}.md"
```

### 3. List & Test

Follow steps 3-5 above.

## Notes

- Always inherit from `BaseAdapter` to get safe copy behavior
- The `transform()` method handles format conversion
- Each agent may have unique requirements—check their docs
- Consider whether the agent uses single files or skill folders
