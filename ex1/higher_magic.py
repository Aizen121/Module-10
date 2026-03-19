def spell_combiner(spell1: callable, spell2: callable) -> callable:
    def combined(x):
        return f"{spell1(x)}, {spell2(x)}"
    return combined


def power_amplifier(base_spell: callable, multiplier: int) -> callable:
    def amplifier(x):
        return base_spell(x) * multiplier
    return amplifier


def conditional_caster(condition: callable, spell: callable) -> callable:
    def cast(x):
        if condition(x):
            return spell(x)
        return x
    return cast


def spell_sequence(spells: list[callable]) -> callable:
    def sequence(x):
        result = x
        for spell in spells:
            result = spell(result)
        return result
    return sequence


def main():
    def Feriball(target: str):
        return f"Fireball hits {target}"

    def Heal(target: str):
        return f"Heals {target}"

    print("\nTesting spell combiner...")
    combined = spell_combiner(Feriball, Heal)
    result = combined("Dragon")
    print(f"Combined spell result: {result}")

    def base_spell(power: int):
        return power
    print("\nTesting power amplifier...")
    amplifier = power_amplifier(base_spell, 10)
    original = base_spell(10)
    result_amplifier = amplifier(3)
    print(f"Original: {original}, Amplified: {result_amplifier}")


if __name__ == "__main__":
    main()
