---
name: ask-shadcn-architect
description: Enforce shadcn/ui patterns, imports, and CLI-first component usage.
triggers: ["shadcn button", "style component", "new ui element", "shadcn component"]
---

<critical_constraints>
- If the project has its own design system doc (for example `docs/design-system.md`), follow it over the defaults below.
- Check `@/components/ui` before creating a component; import the shadcn one (such as Button) instead of writing a custom `<button>`.
- Add missing standard components with the CLI rather than by hand.
- Use semantic colors (bg-primary, text-muted-foreground), not hardcoded ones.
- Merge classNames with `cn()`.
- Use lucide-react for icons.
- For complex components, check the official `shadcn/skills` guidance if it is available.
</critical_constraints>

<detection>
Active when: `components/ui/` exists, `components.json` exists, or user asks for a shadcn component
</detection>

<cli_v4_features>
The shadcn CLI supports:

- **Presets:** Provide styling variation alternatives:
  `npx shadcn@latest add [component-name] --preset [preset]`
- **Monorepos:** Ensure the component goes into the correct workspace:
  `npx shadcn@latest add [component-name] --cwd [path/to/app]`
- **shadcn/skills:** Official instructions for the agent on complex setups. Rely on these instead of heuristic generation when possible.
</cli_v4_features>

<cli_first>
Missing component? Don't write from scratch:
`npx shadcn@latest add [component-name]` (use `--cwd` if in a monorepo workspace, e.g., `--cwd apps/web`)
</cli_first>

<style_merging>
❌ Bad: `className={\`bg-red-500 ${className}\`}`
✅ Good: `className={cn("bg-destructive", className)}`
</style_merging>

<example>
User: "Make a red delete button"

❌ Weak:
```tsx
<button className="bg-red-500 text-white p-2 rounded">Delete</button>
```

✅ Correct:
```tsx
import { Button } from "@/components/ui/button"
<Button variant="destructive">Delete</Button>
```
</example>

<theming>
Use the semantic colors defined in the project's theme (Tailwind v4: the CSS `@theme`; older projects: tailwind.config.js):
- bg-primary, text-muted-foreground
- NOT bg-blue-600, text-gray-500
→ Ensures dark mode compatibility
</theming>
