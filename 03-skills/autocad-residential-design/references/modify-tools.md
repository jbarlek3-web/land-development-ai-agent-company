# Modify Tools in AutoCAD 2023

The Modify tools (Home tab, Modify panel) are essential for revising and adjusting designs.

## Selecting Entities
AutoCAD prompts `Select objects:` before or during modify commands.
- **Individual Selection:** Click directly on objects one by one.
- **Window Selection (Left to Right):** Click a point in space, move right, and click again. Creates a solid-line box. Only selects objects completely inside the window.
- **Crossing Window (Right to Left):** Click a point in space, move left, and click again. Creates a dashed-line box. Selects anything inside or touching the window.
- **Lasso Selection:** Click and hold the mouse button, then drag to draw an irregular selection area. Follows the same Left-to-Right (Window) or Right-to-Left (Crossing) rules.
- Press `Enter` or right-click to finish selecting objects.

## Erase Command
Removes entities from the drawing.
1. Select Erase.
2. Select the objects to remove.
3. Right-click or press `Enter` to complete.

## Copy and Move Commands
Both commands follow the exact same workflow: select objects, pick a base point, pick a destination point.
1. Select Copy or Move.
2. Select the objects and right-click.
3. Pick a Base Point (use OSNAPs for precision, like an endpoint or center).
4. Pick the second point (the destination). You can use OSNAPs, or use Polar Tracking to point a direction and type a distance.
5. For Copy, the command repeats until you press `Enter` or `Esc`.

## Rotate Command
Rotates objects around a specified base point.
1. Select Rotate.
2. Select the objects and right-click.
3. Pick the Base Point (the pivot point).
4. Type the rotation angle and press `Enter`.
   - Positive angles rotate counter-clockwise.
   - Negative angles (e.g., `-45`) rotate clockwise.

## Scale Command
Resizes objects uniformly relative to a base point.
1. Select Scale.
2. Select the objects and right-click.
3. Pick the Base Point (the point that will remain stationary).
4. Type a Scale Factor and press `Enter`.
   - A factor of `2` doubles the size.
   - A factor of `.5` halves the size.
