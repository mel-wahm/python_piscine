from typing import Any, Callable

green = '\033[92m'
light_green = '\033[32m'
light_blue = '\033[94m'
red = '\033[91m'
end = '\033[0m'
bold = "\033[1m"


def mage_counter() -> Callable[[], int]:
    count = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    def accumulator(inc: int) -> int:
        nonlocal initial_power
        initial_power += inc
        return initial_power
    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    def enchantment_description(item_name: str) -> str:
        return f'{enchantment_type} {item_name}'
    return enchantment_description


def memory_vault() -> dict[str, Callable[..., Any]]:
    vault = {}

    def store(key: Any, value: Any) -> None:
        vault[key] = value

    def recall(key: Any) -> Any:
        if key in vault:
            return vault[key]
        return 'Memory not found'

    return {
        'store': store,
        'recall': recall
    }


counter = mage_counter()
print(f'{bold}{light_green}Testing counter:{end}')
print(f'{light_blue}test 1:{end}', counter())
print(f'{light_blue}test 2:{end}', counter())
print(f'{light_blue}test 3:{end}', counter())
print()


original = 5
inc = 3
accumulator = spell_accumulator(5)
print(f'{bold}{light_green}Testing accumulator:{end}')
print(f'{green}Original -> {original}, Increment -> {inc}{end}')
print(f'{light_blue}Number after 1st call:{end} {accumulator(3)}')
print(f'{light_blue}Number after 2nd call:{end} {accumulator(3)}')
print(f'{light_blue}Number after 3rd call:{end} {accumulator(3)}')
print()


enchantment_type = 'Broken'
item_name = 'Axe'

print(f'{bold}{light_green}Testing enchantment_factory:{end}')
factory = enchantment_factory(enchantment_type)
print(factory(item_name))
print()

vault = memory_vault()
print(f'{bold}{light_green}Testing memory_vault:{end}')
print()

print("Trying to retrieve the value of key 'Slow' (Non existing): ")
print(f"   retrieving result --> {red}{vault.get('recall')('Slow')}{end}")
print()

print("Adding key-value using store: (vault.get('store')('Slow', 'Runner'))")
vault.get('store')('Slow', 'Runner')

print(f"   retrieving result --> "
      f"{light_green}{vault.get('recall')('Slow')}{end}")
