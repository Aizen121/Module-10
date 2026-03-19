from functools import wraps
import time


def spell_timer(func: callable) -> callable:
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Casting {func.__name__}...")
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Spell completed in {end - start: .3f} seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> callable:
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if args[2] < min_power:
                return "Insufficient power for this spell"
            return func(*args, **kwargs)
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> callable:
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    func(*args, **kwargs)
                except Exception:
                    return (f"Spell failed, retrying... {attempt} /"
                            f"{max_attempts}")
            return f"Spell casting failed after {max_attempts} attempts"
        return wrapper
    return decorator


class MageGuild:
    def __init__(self, name: str):
        if not self.validate_mage_name(name):
            raise ValueError(f"Invalid mage name: {name}")
        self.name = name

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return len(name) >= 3 and all(c.isalpha() or c == " " for
                                      c in name)

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with power {power}"


def main():
    print("\nTesting spell timer...")

    @spell_timer
    def fireball():
        time.sleep(0.1)
        return "fireball cast!"

    result = fireball()
    print(f"Result: {result}")

    print("\nTesting MageGuild...")
    name_true = MageGuild.validate_mage_name("bo bo")
    print(name_true)
    name_false = MageGuild.validate_mage_name("BHO1")
    print(name_false)

    mage = MageGuild("Arcane Mage")
    print(mage.cast_spell("lightening", 15))
    print(mage.cast_spell("lightening", 9))


if __name__ == "__main__":
    main()
