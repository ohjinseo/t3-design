---
name: t3-design
description: Design, prototype, implement or review T3 Code inspired desktop workspaces across coding agents. Use for developer tools, dense lists, inspectors, command palettes, and Tauri or React apps when T3 styling is requested. Skip marketing pages, unrelated backend work, and changing the T3 host theme.
---

# T3 Design

Read [system.md](references/system.md) for the source baseline and [review.md](references/review.md) before delivery. Resolve bundled files from the directory containing this SKILL.md. Use the host's available file, command and preview tools. When scripting is unavailable, adapt the HTML template and CSS directly. If rendering is unavailable, deliver the file and clearly separate source inspection from visual verification.

1. Honor the requested mode. For review, report observed issues without editing. For a targeted polish, preserve navigation, order, sizing and color choices outside the request. For a new workspace, identify the user's main decision, the object they return to, and the evidence they need. Inspect existing components, shortcuts, theme variables and real data shapes first.
2. Choose the smallest useful layout. Use a project tree plus master/detail for repeated inspection, a single searchable list and preview for launchers, or an editor and docked output for authoring. Do not force three columns. Give one action a stable home. Keep selection when changing a filter where possible. Write down entry, success, no results, invalid input, cancellation, and recovery.
3. Start from [assets/tokens.css](assets/tokens.css). Map its names to local tokens. Reuse the project's controls. [assets/workspace.html](assets/workspace.html) illustrates the interaction contract. Keep icons for navigation and actions. Use text-only section tabs by default. Avoid decorative metrics, gradients, floating glass, cursor tilt, fake window controls, and repeated success badges. Preserve explicitly requested exceptions.
4. For an interactive concept, run `python3 <skill-dir>/scripts/preview.py --title "App name" --output <new-file>.html`. Supply `--items path.json` for a UTF-8 array of objects with string fields name, group and detail. Customize the generated file for the real workflow. Replace placeholder actions, label simulated behavior, keep private data out of shareable files, and show the rendered result if the host supports it. The example never reads host project data automatically.
5. For implementation, separate application state, command handlers and presentation. Bind menus, buttons and shortcuts to the same actions. Keep native file access behind the application boundary. Do not change global styles or add dependencies solely to imitate a reference.
6. Test the primary path and keyboard path, inspect narrow and wide renders, then report verified behavior and gaps. Do not infer conformance from token matching. Distinguish source measurements from project-specific decisions.
