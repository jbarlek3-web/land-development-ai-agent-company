---
name: autocad-residential-design
description: AutoCAD residential design drafting assistant. Use when helping users draw floor plans, elevations, or architectural details in AutoCAD 2023; setting up drawings with the Architectural Imperial template; using precision drawing, object snap, modify tools, annotations, or printing workflows in AutoCAD.
license: None
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# AutoCAD Residential Design

This skill provides procedural knowledge for assisting users with residential design and drafting tasks in AutoCAD 2023. It covers setting up drawings, using precision drawing tools, modifying geometry, and preparing drawings for plotting.

## Source and scope

- Source: Drive package `autocad-residential-design.skill` (folder "Real Estate Skills", modified Oct 19, 2026), adopted Nov 16, 2026 essentially as-is. Provenance is unknown; the source frontmatter says `license: None`, and that label is preserved here.
- Scope is deliberately narrow and beginner-level: drawing setup, precision drawing, object snaps, modify tools, annotations, and plotting. It does not cover layers, dimensions, blocks, hatching, layouts/paper space (beyond drafting in Model Space), XREFs, or sheet sets. Do not expand its scope without a separate review.
- Specific user-interface claims in the references (menu paths, template locations, default colors) are carried over from the source as given and have not been verified against a live AutoCAD 2023 install. If a step does not match what the user sees, say so and work from what is on their screen rather than insisting the reference is right.

## Guardrails

- **Drafting assistance only.** Help the user drive AutoCAD commands and set up drawings. Output produced with this skill is not sealed or stamped architectural work, and nothing here is a code-compliance review.
- **Not a survey.** Drafting help under this skill never produces a survey, a boundary determination, or a plat. The surveyor's word governs boundaries; preliminary parcel maps are Site Research's deliverable and are always marked PRELIMINARY, never a licensed survey.
- This skill contains no pricing, no outreach, no legal content, and no data sources. It has no scripts.

## Core Workflow

When assisting a user with an AutoCAD drafting task, follow these steps to ensure accuracy and correct architectural setup:

1. **Assess the drafting requirement:**
   - Determine if this is a new drawing setup, a modification to existing geometry, or an annotation/plotting task.

2. **Drawing Setup (if new drawing):**
   - Read `references/drawing-setup.md` to guide the user in selecting the `Architectural Imperial.dwt` template, switching to Model Space, and configuring units.

3. **Drafting and Precision (if drawing new geometry):**
   - Read `references/precision-drawing.md` for instructions on using Line, Rectangle, and Circle commands with precise lengths and angles.
   - Read `references/object-snaps.md` for ensuring accurate connections between lines using Running OSNAP and snap symbols.

4. **Modifying Geometry (if revising existing work):**
   - Read `references/modify-tools.md` for guidance on Erase, Copy, Move, Rotate, and Scale commands, including proper base point selection and selection window techniques.

5. **Annotation and Output (if finalizing drawing):**
   - Read `references/annotations-and-printing.md` for adding Multiline Text (Mtext) and configuring the Plot dialog box for PDF or paper output.

## Reference Index

Load these files only when required by the workflow step:

- `references/drawing-setup.md` - Template selection, Model Space, units, grid, and coordinate systems.
- `references/precision-drawing.md` - Line, Rectangle, Circle commands; Polar Tracking; Dynamic Input.
- `references/object-snaps.md` - Running OSNAP setup, snap symbols, and single-pick overrides.
- `references/modify-tools.md` - Erase, Copy, Move, Rotate, Scale; base points; Window vs. Crossing selection.
- `references/annotations-and-printing.md` - Mtext creation/editing, text height, Plot dialog settings, and PDF output.
- `references/command-reference.md` - Quick-lookup table for all commands, ribbon paths, and keyboard shortcuts.
