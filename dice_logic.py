import random

VALID_SPEEDS = {1, 2, 4}


def roll_die() -> int:
    """Return a random integer between 1 and 6 inclusive."""
    return random.randint(1, 6)


def get_dice_variant(dots: int) -> str:
    """Return the image filename for a given die value (1-6) and random variant (1-4)."""
    if not 1 <= dots <= 6:
        raise ValueError(f"Dice dots must be between 1 and 6, got {dots}")
    variant = random.randint(1, 4)
    return f"dice_{dots}({variant}).png"


def get_frame_duration_ms(speed: int, base_ms: int = 50) -> int:
    """Calculate animation frame duration in milliseconds based on speed multiplier."""
    if speed not in VALID_SPEEDS:
        raise ValueError(f"Speed must be one of {sorted(VALID_SPEEDS)}, got {speed}")
    return base_ms // speed

def get_dice_sum(die1: int, die2: int) -> int:
    """Return the sum of two dice values (each between 1 and 6)."""
    if not (1 <= die1 <= 6 and 1 <= die2 <= 6):
        raise ValueError(f"Dice values must be between 1 and 6, got {die1} and {die2}")
    return die1 + die2 + 1