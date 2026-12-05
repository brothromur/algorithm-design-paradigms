from typing import List, Tuple

Cell = Tuple[int, int]
Tromino = Tuple[Tuple[Cell, Cell, Cell], int]   # (three cells, color)

BLUE = 0
YELLOW = 1
GREEN = 2


def solve(top: int, left: int, size: int,
        hole_row: int, hole_col: int, tiles: List[Tromino]) -> None:
    # Tiles the square starting at (top, left) with side length `size`.
    # (hole_row, hole_col) is the one cell in this square that stays empty.

    # Base case: 2x2 square -> the 3 cells that are not the hole form one tile
    if size == 2:
        cells: List[Cell] = []
        for r in range(top, top + 2):
            for c in range(left, left + 2):
                if r != hole_row or c != hole_col:
                    cells.append((r, c))

        # top-left / bottom-right blocks yellow, top-right / bottom-left green
        if (top // 2 + left // 2) % 2 == 0:
            color = YELLOW
        else:
            color = GREEN

        tiles.append(((cells[0], cells[1], cells[2]), color))
        return

    half: int = size // 2
    mid_row: int = top + half
    mid_col: int = left + half

    # the 4 cells around the center of the square
    tl_center: Cell = (mid_row - 1, mid_col - 1)
    tr_center: Cell = (mid_row - 1, mid_col)
    bl_center: Cell = (mid_row, mid_col - 1)
    br_center: Cell = (mid_row, mid_col)

    # the hole of each quadrant starts as its center cell
    tl_hole: Cell = tl_center
    tr_hole: Cell = tr_center
    bl_hole: Cell = bl_center
    br_hole: Cell = br_center

    # find which quadrant holds the real hole
    if hole_row < mid_row and hole_col < mid_col:        # top-left
        tl_hole = (hole_row, hole_col)
        center_cells = (tr_center, bl_center, br_center)
    elif hole_row < mid_row and hole_col >= mid_col:     # top-right
        tr_hole = (hole_row, hole_col)
        center_cells = (tl_center, bl_center, br_center)
    elif hole_row >= mid_row and hole_col < mid_col:     # bottom-left
        bl_hole = (hole_row, hole_col)
        center_cells = (tl_center, tr_center, br_center)
    else:                                                # bottom-right
        br_hole = (hole_row, hole_col)
        center_cells = (tl_center, tr_center, bl_center)

    # place the central tromino (always blue)
    tiles.append((center_cells, BLUE))

    # solve the 4 quadrants
    solve(top,     left,    half, tl_hole[0], tl_hole[1], tiles)
    solve(top,     mid_col, half, tr_hole[0], tr_hole[1], tiles)
    solve(mid_row, left,    half, bl_hole[0], bl_hole[1], tiles)
    solve(mid_row, mid_col, half, br_hole[0], br_hole[1], tiles)


def tileTromino(n: int, missingRow: int, missingCol: int) -> List[Tromino]:
    tiles: List[Tromino] = []
    solve(0, 0, 2 ** n, missingRow, missingCol, tiles)
    return tiles


# ---------- helpers & tests ----------
COLOR_CHAR = {BLUE: "B", YELLOW: "Y", GREEN: "G"}


def draw_board(n: int, missing_row: int, missing_col: int,
               tiles: List[Tromino]) -> None:
    size = 2 ** n
    grid = [[" . "] * size for _ in range(size)]
    grid[missing_row][missing_col] = "XXX"

    for idx, (cells, color) in enumerate(tiles):
        label = f"{COLOR_CHAR[color]}{idx:02d}"
        for r, c in cells:
            grid[r][c] = label

    for row in grid:
        print(" ".join(row))


def is_valid(n: int, missing_row: int, missing_col: int,
             tiles: List[Tromino]) -> bool:
    size = 2 ** n
    if len(tiles) != (size * size - 1) // 3:
        return False

    owner = [[-1] * size for _ in range(size)]
    color_grid = [[-1] * size for _ in range(size)]

    for idx, (cells, color) in enumerate(tiles):
        if color not in (BLUE, YELLOW, GREEN):
            return False
        if len(set(cells)) != 3:
            return False

        rows = [r for r, _ in cells]
        cols = [c for _, c in cells]
        # 3 distinct cells form an L-tromino iff they fit inside a 2x2 box
        if max(rows) - min(rows) != 1 or max(cols) - min(cols) != 1:
            return False

        for r, c in cells:
            if not (0 <= r < size and 0 <= c < size):
                return False
            if (r, c) == (missing_row, missing_col):
                return False
            if owner[r][c] != -1:
                return False
            owner[r][c] = idx
            color_grid[r][c] = color

    # Check every non-hole cell is covered and adjacent tiles have different colors
    for r in range(size):
        for c in range(size):
            if (r, c) == (missing_row, missing_col):
                continue
            if owner[r][c] == -1:
                return False
            for dr, dc in ((0, 1), (1, 0)):
                nr, nc = r + dr, c + dc
                if nr < size and nc < size and owner[nr][nc] != -1:
                    if owner[nr][nc] != owner[r][c] and color_grid[nr][nc] == color_grid[r][c]:
                        return False

    return True


def run_test(test_id: int, n: int, missing_row: int, missing_col: int) -> None:
    size = 2 ** n
    tiles = tileTromino(n, missing_row, missing_col)
    print(f"Test {test_id}: n = {n} ({size}x{size}), hole = ({missing_row}, {missing_col})")
    print(f"Tiles placed: {len(tiles)}")
    draw_board(n, missing_row, missing_col, tiles)
    print("Valid:", "YES" if is_valid(n, missing_row, missing_col, tiles) else "NO")
    print()


if __name__ == "__main__":
    run_test(1, 1, 0, 1)  # 2x2 base case, hole in top-right
    run_test(2, 2, 1, 2)  # 4x4 board, interior hole
    run_test(3, 3, 5, 2)  # 8x8 board, hole in bottom-left quadrant