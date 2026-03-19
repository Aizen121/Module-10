def mage_counter() -> callable:
    count = 0

    def ft_count() -> int:
        nonlocal count
        count += 1
        return count
    return ft_count


def spell_accumulator(initial_power: int) -> callable:
    power = initial_power

    def add_power(amount: int) -> int:
        nonlocal power
        power += amount
        return power
    return add_power


def enchantment_factory(enchantment_type: str) -> callable:
    def enchant(item: str) -> str:
        return f"{enchantment_type} {item}"
    return enchant


def memory_vault() -> dict[str, callable]:
    vault: dict = {}

    def store(key: str, value):
        vault[key] = value

    def recall(key: str) -> str:
        return f'{vault.get(key, "Memory not found")}'
    return {"store": store, "recall": recall}


def main():
    print("\nTesting mage counter...")
    counter = mage_counter()
    print(f"call 1: {counter()}")
    print(f"call 2: {counter()}")
    print(f"call 3: {counter()}")
    Flaming = enchantment_factory("Flaming")
    result1 = Flaming("Sword")
    Frozen = enchantment_factory("Frozen")
    result2 = Frozen("Shield")

    print("\nTesting enchantment factory...")
    print(f"{result1}")
    print(f"{result2}")


if __name__ == "__main__":
    main()
