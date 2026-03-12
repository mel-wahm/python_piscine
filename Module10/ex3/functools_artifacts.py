from functools import reduce, partial, lru_cache, singledispatch
from operator import add, mul
from typing import Any, Callable

red_color = "\033[91m"
green_color = "\033[92m"
blue_color = "\033[94m"
yellow_color = "\033[93m"
End = "\033[0m"
bold = "\033[1m"
light_green = "\033[32m"


def spell_reducer(spells: list[int], operation: str) -> int:
    operations: dict[str, Callable[[int, int], int]] = {
        'add': add,
        'multiply': mul,
        'max': max,
        'min': min
    }
    if operation not in operations:
        raise ValueError(f"Unsupported operation: {operation}")
    return reduce(operations[operation], spells)


def partial_enchanter(base_enchantment:
                      Callable[..., str]) -> dict[str, Callable[..., str]]:
    fire_enchant = partial(base_enchantment, power=50, element='fire')
    ice_enchant = partial(base_enchantment, power=50, element='ice')
    lightning_enchant = \
        partial(base_enchantment, power=50, element='lightning')

    return {
        'fire_enchant': fire_enchant,
        'ice_enchant': ice_enchant,
        'lightning_enchant': lightning_enchant
    }


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError('This only accepts non-negative values')
    if n <= 1:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @singledispatch
    def dispatcher(arg: Any) -> str:
        raise ValueError(f'{red_color}The function does not support '
                         f'variables of type {type(arg).__name__}{End}')

    @dispatcher.register
    def _(arg: str) -> str:
        return (f'{light_green}Enchantment: {arg} applied{End}')

    @dispatcher.register
    def _(arg: int) -> str:
        return (f'{light_green}Damage spell: {arg} damage dealt{End}')

    @dispatcher.register
    def _(arg: list) -> str:
        return (f'{light_green}Spell cast at {arg}{End}')

    return dispatcher


'**************************************************************'
print(f'{bold}{yellow_color}Testing spell_reducer:{End}')
print(f'{green_color}Calculating 5! using the list: '
      f'{[1, 2, 3, 4, 5]}{End}')
try:
    result = spell_reducer([1, 2, 3, 4, 5], 'multiply')
    print('1 * 2 * 3 * 4 * 5 =', end=' ')
    print(result)
except ValueError as e:
    print(f'Error: {e}')
print()

print(f'{green_color}Finding max in list: '
      f'{[10, 12, -3, 42, -5]}{End}')
try:
    result = spell_reducer([10, 12, -3, 42, -5], 'max')
    print('max =', result)
except ValueError as e:
    print(f'Error: {e}')
print()

'**************************************************************'


'**************************************************************'
print(f'{bold}{yellow_color}Testing base_enchanter:{End}')


def base_enchanter(power: int, element: str, target: str) -> str:
    return (f'{red_color}{element}{End} '
            f'targeted {blue_color}{target}{End} with {power} power')


dict_of_functions = partial_enchanter(base_enchanter)

print(dict_of_functions['fire_enchant'](target='water'))
print(dict_of_functions['ice_enchant'](target='wind'))
print(dict_of_functions['lightning_enchant'](target='tree'))
print()
'**************************************************************'

'**************************************************************'
print(f'{bold}{yellow_color}Testing memoized_fibonacci:{End}')
print(f'{red_color}Testing small numbers: {End}')

print(f'{green_color}fib(3){End} = {memoized_fibonacci(3)}')
print(f'{green_color}fib(5){End} = {memoized_fibonacci(5)}')
print(f'{green_color}fib(10){End} = {memoized_fibonacci(10)}')
print()

print(f'{red_color}Testing big numbers: {End}')

print(f'{green_color}fib(20){End} = {memoized_fibonacci(20)}')
print(f'{green_color}fib(30){End} = {memoized_fibonacci(30)}')
print(f'{green_color}fib(50){End} = {memoized_fibonacci(50)}')
print()

print(f'{red_color}Testing very large numbers: {End}')

print(f'{green_color}fib(70){End} = {memoized_fibonacci(70)}')
print(f'{green_color}fib(100){End} = {memoized_fibonacci(569)}')
print(f'{blue_color}Without caching, '
      'this would take millions of years to be calculated')
print()
'**************************************************************'

'**************************************************************'
print(f'{bold}{yellow_color}Spell_dispatcher:{End}')


dis = spell_dispatcher()
try:
    print('Testing with string')
    print(dis('fire'))
    print('Testing with integer')
    print(dis(10))
    print('Testing with list')
    print(dis([1, 2, 3]))
    print('Testing with unsupported type (float)')
    print(dis(2.5))
except Exception as e:
    print(f'{red_color}Error: {e}')
