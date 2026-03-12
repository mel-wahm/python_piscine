from datetime import datetime as dt
from functools import wraps
import time
from typing import Any, Callable

red_color = "\033[91m"
green_color = "\033[92m"
blue_color = "\033[94m"
yellow_color = "\033[93m"
bold = "\033[1m"
light_blue_color = "\033[96m"
E = "\033[0m"


def spell_timer(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        time_before = dt.now()
        print(f'{red_color}Casting function name...{E}')
        result = func(*args, **kwargs)
        time_after = dt.now()
        time_needed = round((time_after - time_before).total_seconds(), 3)
        print(f'{green_color}Spell completed in {time_needed} seconds{E}')
        return result
    return wrapper


def power_validator(min_power: int) -> Callable[..., Any]:
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            power: Any = args[2] if len(args) > 2 else args[0]
            if power < min_power:
                return 'Insufficient power for this spell'
            return func(*args, **kwargs)
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> Callable[..., Any]:
    if max_attempts < 0:
        max_attempts = 0

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            attempts = 1
            while True:
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempts < max_attempts:
                        print(f'Spell failed, '
                              f'retrying... ({attempts}/{max_attempts})')
                        time.sleep(1)
                        pass
                    else:
                        raise ValueError(f"{bold}{red_color}-> "
                                         f"Spell casting failed after "
                                         f"{max_attempts} attempts{E}")
                attempts += 1
        return wrapper
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return len(name) >= 3 and name.replace(' ', '').isalpha()

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


print(f'{yellow_color}=' * 60)
print(f'{bold}{yellow_color}Testing spell_timer:{E}')


@spell_timer
def func(*args: Any) -> tuple[Any, ...]:
    time.sleep(0.2)
    return tuple(map(lambda x: x ** 2, args))


print('Return result:', func(1, 2, 3))
print(f'{yellow_color}=' * 60)

print()
print()

print(f'{yellow_color}=' * 60)

print(f'{bold}{yellow_color}Testing power_validator:{E}')


@power_validator(10)
def func(*args: Any) -> list[Any]:
    return list(map(lambda x: x ** 2, args))


print(f'{red_color}Testing with valid input:{E}')
print(f'{green_color}Return result: {func(10, 20, 100)}{E}')
print()


print(f'{red_color}Testing with invalid input:{E}')
print(f'{green_color}Return result: {func(5, 0, 8)}{E}')

print(f'{yellow_color}=' * 60)
print()

print(f'{yellow_color}=' * 60)
print(f'{bold}{yellow_color}Testing retry_spell:{E}')

print(f'{light_blue_color}Testing with invalid input:{E}')


@retry_spell(5)
def func(*args: Any, **kwargs: Any) -> list[int]:
    return [int(x) for x in args]


try:
    print(func('hi', 'there'))
except ValueError as e:
    print(f'\n{e}')

print()
print(f'{light_blue_color}Testing with valid input:{E}')


@retry_spell(3)
def func(*args: Any, **kwargs: Any) -> list[int]:
    return [int(x) for x in args]


try:
    print(f'{green_color}Return result:', func('1', '2', '3'))
except ValueError as e:
    print(f'\n{e}')

print(f'{yellow_color}=' * 60)

print(f'{yellow_color}=' * 60)
print(f'{bold}{yellow_color}Testing MageGuild:{E}')

guild = MageGuild()

print(f'{light_blue_color}Testing validate_mage_name:{E}')
print(f'Valid name "Gandalf": '
      f'{green_color}{MageGuild.validate_mage_name("Dexter")}{E}')
print(f'Invalid name "Ab": {red_color}{MageGuild.validate_mage_name("Q")}{E}')
print()

print(f'{light_blue_color}Testing cast_spell:{E}')
print(f'Valid power (15): {green_color}{guild.cast_spell("Fireball", 15)}{E}')
print(f'Invalid power (5): {red_color}{guild.cast_spell("Fireball", 5)}{E}')
print(f'{yellow_color}=' * 60)
