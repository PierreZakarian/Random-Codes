import random


def roll_dice(amount: int) -> list[int]:
    return [random.randint(1, 6) for _ in range(amount)]


results = roll_dice(5)
print(f"Dice rolls: {results}")
print(f"Total score: {sum(results)}")