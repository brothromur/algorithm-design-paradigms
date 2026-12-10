import time
from point_coloring import point_coloring

AUTO_SECONDS = None   # None = press Enter between cases; or a number (e.g. 6) to auto-advance


def pause():
    if AUTO_SECONDS is None:
        try:
            input("\n[Press Enter for the next case]\n")
        except EOFError:
            pass
    else:
        time.sleep(AUTO_SECONDS)


def is_balanced(points, colors):
    # on every horizontal and vertical line, black and white counts differ by at most 1
    for axis in (0, 1):
        lines = {}
        for k, p in enumerate(points):
            lines.setdefault(p[axis], []).append(colors[k])
        for line in lines.values():
            if abs(line.count('B') - line.count('W')) > 1:
                return False
    return True


def show(title, points):
    colors = point_coloring(len(points), points)
    print("=" * 60)
    print(title)
    print(f"n = {len(points)} points")
    print("colors (same order as the points):", colors, "\n")
    width = max(p[0] for p in points) + 1
    height = max(p[1] for p in points) + 1
    grid = [['.'] * width for _ in range(height)]
    for p, c in zip(points, colors):
        grid[p[1]][p[0]] = c
    print("\n".join("   " + " ".join(row) for row in grid))
    print("\n(B = black, W = white, . = no point)")
    for axis, name in ((1, "row"), (0, "column")):
        for value in sorted({p[axis] for p in points}):
            line = [colors[k] for k, p in enumerate(points) if p[axis] == value]
            print(f"  {name} {value}: {line.count('B')} black, {line.count('W')} white")
    print(f"\nevery row and column balanced = {is_balanced(points, colors)}")
    pause()


SIXTEEN = [(0, 0), (1, 0), (4, 0), (6, 0),
           (0, 1), (2, 1), (3, 1), (5, 1),
           (1, 2), (3, 2), (5, 2), (6, 2),
           (1, 3), (2, 3), (4, 3), (6, 3)]                   # one long path
RECTANGLE = [(0, 0), (2, 0), (2, 1), (0, 1)]                 # a cycle
LINE = [(0, 0), (1, 0), (2, 0)]                              # a path plus a leftover point

show("Case 1: 16 points, one long path (the example from the slides)", SIXTEEN)
show("Case 2: rectangle, a cycle", RECTANGLE)
show("Case 3: three points on a line, a path with a leftover point", LINE)
