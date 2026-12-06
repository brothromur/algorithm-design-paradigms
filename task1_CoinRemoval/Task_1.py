# Function Inputs:
# n: number of coins
# char coins[] : coins represented using a character array containing only H (Heads) and T (Tails)
# int flips[] : stores the index of removed coin (assuming that Coins are numbered starting from 1 in the removal sequence although array indices start from 0)
# int count : the number of coins removed

# Function Outputs:
# a boolean possible: to tell if it is possible to remove all coins
# given that: A coin can only be removed if it currently shows Heads (H).
# and when a coin is removed, only its immediate original neighbors are flipped, provided they have not already been removed.

def removeCoins(n, coins, flips, count):

    removed = [False] * 100
    remaining = n
    count = 0

    # Loop on the remaining coins
    while remaining > 0:

        i = 0

        # Find the first Heads coin from the left (greedy)
        while i < n and (removed[i] or coins[i] != 'H'):
            i += 1

        # No Heads coin found
        if i == n:
            return False

        # Remove Heads coin
        removed[i] = True
        remaining -= 1

        flips[count] = i + 1
        count += 1

        # Flip its left neighbor
        if i > 0 and not removed[i - 1]:
            if coins[i - 1] == 'H':
                coins[i - 1] = 'T'
            else:
                coins[i - 1] = 'H'

        # Flip its right neighbor
        if i < n - 1 and not removed[i + 1]:
            if coins[i + 1] == 'H':
                coins[i + 1] = 'T'
            else:
                coins[i + 1] = 'H'

    return True


# Main program

# Takes the number of coins as input
n = int(input())

# Takes the state of each coin separately
coins = []

for i in range(n):
    coin = input().strip().upper()
    coins.append(coin)

flips = [0] * 100
count = 0

# Calls algorithm function5
possible = removeCoins(n, coins, flips, count)

# Outputs boolean and flips array
if possible:
    print("Possible")

    print("Removal sequence: ", end="")

    for i in range(n):
        print(flips[i], end=" ")
else:
    print("Not Possible")


# Time complexity: O(n^2)
# Space complexity: O(n)