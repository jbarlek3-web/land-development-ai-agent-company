# Drawing Setup in AutoCAD 2023

## Templates
- Always start a new residential drawing using the `Architectural Imperial.dwt` template (found under Browse Templates -> SheetSets).
- This template presets variables for architectural CAD use, including units (feet and inches) and angles (decimal degrees).
- Warning: Clicking 'New' directly opens a default template that is not optimized for architectural drafting.

## Model Space vs. Paper Space
- All drafting and design must be done in **Model Space**.
- Switch to Model Space by clicking the `Model` tab in the lower-left corner of the screen.
- The drawing window background should be black.
- Turn off the Grid Display toggle via the Status Bar for a cleaner workspace.

## Scale and Coordinates
- AutoCAD is a vector-based program; objects are stored as exact X,Y,Z coordinates relative to the Origin (0,0,0).
- **Always draw full-scale (real-world size)** in Model Space. A 600-foot wall is drawn 600 feet long; a 1/8-inch detail is drawn 1/8 inch long.
- Use Zoom Window or Zoom Extents to navigate between large and small elements.

## Verifying Setup
- Select a drawn line and open the Properties palette (`Ctrl + 1` or View tab -> Palettes panel).
- If lengths are displayed in decimals instead of feet and inches, the wrong template was used. Close the drawing and restart with `Architectural Imperial.dwt`.
