import time
from domino_tiling import tile_dominoes

AUTO_SECONDS = None   # None = press Enter between cases; or a number (e.g. 6) to auto-advance
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghij"


def pause():
    if AUTO_SECONDS is None:
        try:
            input("\n[Press Enter for the next case]\n")
        except EOFError:
            pass
    else:
        time.sleep(AUTO_SECONDS)


def is_valid(n, m1, m2, dominoes):
    covered = {m1, m2}
    for a, b in dominoes:
        if abs(a[0] - b[0]) + abs(a[1] - b[1]) != 1:      # cells must be adjacent
            return False
        for cell in (a, b):
            if cell in covered or not (0 <= cell[0] < n and 0 <= cell[1] < n):
                return False
            covered.add(cell)
    return len(covered) == n * n


def show(title, n, m1, m2, note=""):
    print("=" * 60)
    print(title)
    print(f"n = {n}, missing squares {m1} and {m2}")
    start = time.time()
    possible, dominoes = tile_dominoes(n, m1, m2)
    print(f"possible = {possible}   ({time.time() - start:.3f} s)")
    if possible:
        grid = [['.'] * n for _ in range(n)]
        grid[m1[0]][m1[1]] = grid[m2[0]][m2[1]] = 'X'
        for k, (a, b) in enumerate(dominoes):
            grid[a[0]][a[1]] = grid[b[0]][b[1]] = LETTERS[k]
        print(f"{len(dominoes)} dominoes, valid tiling = {is_valid(n, m1, m2, dominoes)}\n")
        print("\n".join("   " + " ".join(row) for row in grid))
        print("\n(same letter = one domino, X = missing square)")
    elif note:
        print(note)
    pause()


show("Case 1: 4x4 that needs backtracking (the example from the slides)", 4, (1, 0), (3, 1))
show("Case 2: simple 4x4", 4, (0, 0), (0, 1))
show("Case 3: 8x8 board", 8, (0, 0), (7, 6))
show("Case 4: odd 5x5 board", 5, (0, 0), (0, 1),
     "Odd n leaves an odd number of squares, so no tiling exists. Rejected immediately.")
