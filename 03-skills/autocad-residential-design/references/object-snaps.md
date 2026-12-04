# Object Snaps (OSNAP) in AutoCAD 2023

Object Snaps allow you to accurately pick geometric points on existing objects, such as endpoints, midpoints, and intersections. This is critical for creating perfect corners and closed shapes.

## Running OSNAP Mode
Running OSNAP constantly scans the area near the cursor for specific geometric points while AutoCAD awaits input.
1. Toggle Running OSNAP on/off via the Status Bar icon.
2. Configure settings by clicking the down-arrow next to the OSNAP icon and selecting `Object Snap Settings`.
3. For general architectural drafting, check the following standard snaps:
   - Endpoint (Square symbol)
   - Midpoint (Triangle symbol)
   - Center (Circle symbol)
   - Intersection (X symbol)
   - Perpendicular (Right-angle symbol)

## Using OSNAPs
When drawing or modifying (e.g., drawing a Line):
1. Move the cursor near the target point on an existing object.
2. Wait for the specific green OSNAP symbol (and tooltip) to appear.
3. Once the symbol is visible, click to snap precisely to that point. Do not move the mouse after the symbol appears before clicking.

## Overrides and Single Picks
Sometimes you need a snap that is not in your Running OSNAP settings, or you need to isolate a single snap type.
- **Tab Key:** Cycles through available snaps near the cursor.
- **Keyboard Shortcut:** Type the first three letters of a snap (e.g., `END`, `MID`, `CEN`) and press `Enter` to restrict the next pick to that snap type only.
- **Shift + Right-Click:** Opens the OSNAP context menu. Selecting a snap from this menu restricts the next pick to that snap type only, overriding Running OSNAPs temporarily.
