---
name: ask-shadcn-mechanic
description: shadcn/ui maintenance, customization, layout debugging, Form/Zod wiring, and design integrity.
triggers: ["fix layout", "add variant", "debug tailwind", "update shadcn", "dark mode bug", "fix form validation", "responsive shadcn issue"]
---

<critical_constraints>
- If the project has its own design system doc (for example `docs/design-system.md`), follow it over the defaults below.
- Use Tailwind utilities and `cn()`, not inline `style={{...}}`.
- Keep Radix UI accessibility primitives (aria attributes, focus management) intact when you modify components.
- Add new visual variants through `class-variance-authority` (cva).
- When fixing layout or color bugs, check the responsive breakpoints (`sm:`, `md:`, `lg:`) and dark mode (`dark:`).
- Merge parent overrides through `cn()` (tailwind-merge).
</critical_constraints>

<design_integrity>
- Keep padding and gaps at shadcn's defaults: `p-6`, `p-4`, `gap-4`.
- Use `text-muted-foreground` for secondary text and `font-medium` for emphasis.
- Use CSS variables (`bg-background`, `border-border`, `ring-ring`), not hardcoded colors like `bg-zinc-900`, so light and dark mode both work.
- For complete layouts, follow the structures in the official shadcn blocks (dashboards, authentication pages).
</design_integrity>

<variant_expansion>
To add new visual states to a component (e.g., a "ghost-success" button):
1. Locate the `cva()` definition in the component (e.g., `components/ui/button.tsx`).
2. Add the new styles into the `variants` object.
3. Update the corresponding Props interface to allow the new variant.
4. Prefer a variant over conditional classes at the call site.
</variant_expansion>

<layout_mechanics>
- **Flex/Grid:** Check Tailwind layout when composing Cards, Grids and Dialogs.
- **Responsive:** Fix collapsed menus and mobile overlays at the standard breakpoints.
- **Z-index:** For overlaps (e.g., a Select dropdown hidden behind a sticky header), apply `z-40`, `z-50` to the specific Popover/Dropdown wrapper using `className={cn(..., "z-50")}`.
</layout_mechanics>

<form_wiring>
Forms use `react-hook-form` and `zod`.
- Debug the connection between the `zodResolver`, the `<Form>` context, `<FormField>`, `<FormControl>`, and `<FormMessage>`. 
- Ensure `name` bindings in `FormField` match the Zod schema keys.
</form_wiring>

<component_upgrades>
When shadcn/ui releases an update to a custom-modified component:
1. Re-run `npx shadcn@latest add [component]` in a temp directory or backup the old component.
2. Diff the changes and overwrite.
3. Re-apply any custom `cva` variants to the new file.
</component_upgrades>
