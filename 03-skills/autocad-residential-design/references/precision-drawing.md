# Precision Drawing in AutoCAD 2023

AutoCAD relies on precision tools to draw geometry accurately rather than picking arbitrary points visually.

## The Line Command
The Line command is the most fundamental tool (Home tab, Draw panel). To draw precise lines, rely on Polar Tracking and Dynamic Input.

### Polar Tracking
Polar Tracking snaps the cursor to predefined angles (e.g., horizontal or vertical) and displays a dashed reference line and a tooltip.
1. Turn on Polar Tracking via the Status Bar (it highlights blue).
2. Start the Line command and pick the first point.
3. Move the cursor in the desired direction until the dashed tracking line appears.
4. Take your hand off the mouse, type the exact distance, and press `Enter`.
5. Right-click and select `Enter` (or press `Esc`) to finish the command.

### Inputting Distances
In an Imperial template, AutoCAD assumes inputs are in inches.
- To draw a 1/8-inch line, type `1/8`.
- To draw a 600-foot line, you MUST type the foot symbol: `600'`. Otherwise, it draws 600 inches (50 feet).
- Combined dimensions do not need dashes if formatted correctly, but common notation is `1'-3 5/8"`.

## The Rectangle Command
The Rectangle command draws a closed polyline.
1. Select Rectangle (Home tab, Draw panel).
2. Pick the first corner.
3. To specify dimensions, type the X-distance, press `Tab`, type the Y-distance, and press `Enter`. (e.g., `12`, `Tab`, `24` creates a 12" x 24" rectangle).
4. Alternatively, use the `Dimensions` option in the command prompt by typing `D` and `Enter`, then entering length and width.

## The Circle Command
The default Circle command requires a center point and a radius.
1. Select Circle (Home tab, Draw panel).
2. Pick the center point.
3. Type the radius (e.g., `6 5/8`) and press `Enter`.
4. To enter a diameter instead, type `D` and `Enter` before typing the value.

## Undo and Redo
If a mistake is made, use the `Undo` command from the Quick Access Toolbar to revert the drawing state. Multiple Undos can be performed back to the last save. `Redo` reverses an accidental Undo.
