from typing import Optional


def designWineTests(testers: int) -> tuple[
    bool, list[dict[int, list[int]]], dict[tuple[int], int]
]:
    barrels = 1000
    delay = 30
    deadline = 35
    tasting_days = deadline - delay  # Last tasting day is day 5.

    if testers < 1:
        return False, [], {}

    # Find enough result combinations for all barrels.
    outcomes = 2
    while outcomes <= tasting_days + 1 and outcomes ** testers < barrels:
        outcomes += 1

    # Each tester can survive or die on one of five days.
    if outcomes > tasting_days + 1:
        return False, [], {}

    schedule = [{} for tester in range(testers)]  # Barrels per tester and day.
    decoder = {}  # Death-day pattern -> poisoned barrel.

    def divide(first, last, tester, results):
        # One barrel left: save its expected results.
        if first == last:
            decoder[tuple(results + [None] * (testers - tester))] = first
            return

        # Divide the range into smaller ranges.
        size = (last - first + outcomes) // outcomes
        for outcome in range(outcomes):
            start = first + outcome * size
            end = min(start + size - 1, last)
            if start > last:
                break

            # Outcome 0 means no tasting and no death.
            death_day = None
            if outcome > 0:
                if outcome not in schedule[tester]:
                    schedule[tester][outcome] = []

                for barrel in range(start, end + 1):
                    schedule[tester][outcome].append(barrel)

                death_day = delay + outcome

            # Use the next tester for the next split.
            divide(start, end, tester + 1, results + [death_day])

    divide(1, barrels, 0, [])
    return True, schedule, decoder


if __name__ == "__main__":
    testers = int(input("Number of testers: "))
    possible, schedule, decoder = designWineTests(testers)
    print("possible:", possible)

    if possible:
        # This input is only for simulating the test.
        poisoned_barrel = int(input("Poisoned barrel for the test (1-1000): "))
        if not 1 <= poisoned_barrel <= 1000:
            raise ValueError("The barrel number must be between 1 and 1000.")

        death_days = [None] * testers  # None means alive.
        print("\nTesting schedule:")
        for tester in range(testers):
            for day, barrels in schedule[tester].items():
                if barrels:
                    print(f"Tester {tester + 1}, day {day}: {barrels}")
                # Poison causes death 30 days after tasting.
                if poisoned_barrel in barrels:
                    death_days[tester] = day + 30

        print("\nDeath days (None = alive through day 35):", death_days)
        # Look up the exact barrel from the results.
        print("Poisoned barrel found:", decoder[tuple(death_days)])
    else:
        print(f"{testers} testers cannot identify the poisoned barrel by day 35 using whole-day testing.")
        print("schedule:", schedule)
        print("decoder:", decoder)
