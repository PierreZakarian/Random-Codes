import random


def roll_dice(amount: int) -> int:
    return sum(random.randint(1, 6) for _ in range(amount))


def resolve_action(score: int) -> str:
    match score:
        case s if s >= 25:
            return "Critical Hit! Enemy destroyed."
        case s if 15 <= s < 25:
            return "Direct Hit! Heavy damage dealt."
        case s if 8 <= s < 15:
            return "Glancing blow. Minor damage."
        case _:
            return "Miss! The enemy countered."


# Roll 5 dice and get the total
total_score = roll_dice(5)

print(f"Total Roll: {total_score}")
print(f"Outcome: {resolve_action(total_score)}")