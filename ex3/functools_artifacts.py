from functools import reduce, partial, lru_cache, singledispatch
import operator


def spell_reducer(spells: list[int], operation: str) -> int:
    ops = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": max,
        "min": min,
    }
    if operation not in ops:
        raise ValueError("Not a valid operation")
    return reduce(ops[operation], spells)


def partial_enchanter(base_enchantment:
                      callable) -> dict[str, callable]:
    return {
        "fire_enchant": partial(base_enchantment, power=50, element="fire"),
        "ice_enchant": partial(base_enchantment, power=50, element="ice"),
        "lightning_enchant": partial(base_enchantment, power=50,
                                     element="lightninh"),
    }


@lru_cache(maxsize=128)
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> callable:
    @singledispatch
    def dispatch(arg):
        return f"Unknown spell type: {type(arg)}"

    @dispatch.register(int)
    def _(arg):
        return f"Damage spell: {arg} damage dealt"

    @dispatch.register(str)
    def _(arg):
        return f"Enchantment spell: {arg} applied"

    @dispatch.register(list)
    def _(arg):
        return f"Multi-cast: {len(arg)} spells cast"
    return dispatch


def main():
    print("\nTesting spell reducer...")
    try:
        spells = [10, 20, 30, 40]
        result = spell_reducer(spells, "add")
        print(f"Sum: {result}")
        result = spell_reducer(spells, "multiply")
        print(f"Product: {result}")
        result = spell_reducer(spells, "max")
        print(f"Max: {result}")
    except (ValueError, TypeError) as e:
        print(f"{e}")

    print("\nTesting memoized fibonacci...")
    result = memoized_fibonacci(10)
    print(f"Fib(10): {result}")
    result = memoized_fibonacci(15)
    print(f"Fib(15): {result}")


if __name__ == "__main__":
    main()
