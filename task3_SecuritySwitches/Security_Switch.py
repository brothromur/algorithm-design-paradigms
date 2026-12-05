def apply_toggle(index: int, switches: list[bool], toggles: list[int]) -> None:
    """Flips the switch in the array (0-based index) and records the move."""
    switches[index] = not switches[index]
    toggles.append(index)


def flip_switch(
    start: int,
    n: int,
    target_state: bool,
    switches: list[bool],
    toggles: list[int],
) -> None:
    """Recursively sets switches[start..n] all to target_state (True=ON, False=OFF)."""
    if start >= n:
        return

    if start == n-1:
        apply_toggle(n-1, switches, toggles)
        return

    if target_state is False:  # Turn OFF
        flip_switch(start + 2, n, False, switches, toggles)
        apply_toggle(start, switches, toggles)
        flip_switch(start + 2, n, True, switches, toggles)
        flip_switch(start + 1, n, False, switches, toggles)
    else:  # Turn ON
        flip_switch(start + 1, n, True, switches, toggles)
        flip_switch(start + 2, n, False, switches, toggles)
        apply_toggle(start, switches, toggles)
        flip_switch(start + 2, n, True, switches, toggles)


def turn_off_switches(n: int) -> tuple[int, list[int]]:
    switches = [True] * n  # All switches start ON
    toggles: list[int] = []

    flip_switch(0, n, False, switches, toggles)

    return len(toggles), toggles


# ---------- helpers & tests ----------
def is_valid(n: int, toggles: list[int]) -> bool:
    switches = [True] * n
    for idx in toggles:
        if not (0 <= idx < n):
            return False
        # Switch idx (for idx < n - 1) can only be flipped if switch idx + 1
        # is ON and all switches after idx + 1 are OFF.
        if idx < n - 1:
            if not switches[idx + 1] or any(switches[idx + 2:]):
                return False
        switches[idx] = not switches[idx]
    return all(not s for s in switches)


def run_test(test_id: int, n: int) -> None:
    min_moves, toggles = turn_off_switches(n)
    print(f"Test {test_id} (n = {n})")
    print("Min moves:", min_moves)
    print("Toggles:  ", toggles)
    print("Valid:    ", "YES" if is_valid(n, toggles) else "NO")
    print()


if __name__ == "__main__":
    run_test(1, 2)
    run_test(2, 3)
    run_test(3, 5)