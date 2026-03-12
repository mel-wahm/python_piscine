from typing import Any, Callable


def spell_combiner(spell1: Callable[..., Any],
                   spell2: Callable[..., Any]) -> Callable[..., Any]:
    def combined(*args: Any) -> tuple:
        return (spell1(*args), spell2(*args))
    return combined


def power_amplifier(base_spell: Callable[..., Any],
                    multiplier: int) -> Callable[..., Any]:
    return lambda arg: base_spell(arg * multiplier)


def conditional_caster(condition: Callable[..., Any],
                       spell: Callable[..., Any]) -> Callable[..., Any]:
    def caster(*args: Any) -> Any:
        if condition(*args):
            return spell(*args)
        else:
            return 'Spell fizzled'

    return caster


def spell_sequence(spells: list[Callable[..., Any]]) -> Callable[..., Any]:
    def ordered_spells(*args: Any) -> list:
        result = [spell(*args) for spell in spells]
        return list(zip(*result))
    return ordered_spells


'***********************************************************************'

print('*' * 40)
print('Testing spell combiner...')
print()


def fireball(creature: str) -> str:
    return f'Fireball hits {creature}'


def heal(creature: str) -> str:
    return f'{creature} heals'


combined = spell_combiner(fireball, heal)('dragon')
combo = f'Combines spell result: {combined[0]}, {combined[1]}'
print(combo)
print()

'***********************************************************************'

'***********************************************************************'

print('*' * 40)
print('Testing power amplifier...')
print()


def divider(num: int) -> float:
    return round((num / 2), 2) if num else 0


original = 10
amplified = int(power_amplifier(divider, 6)(original))
print(f'Original: {original}, Amplified: {amplified}')
print()

'***********************************************************************'

print('*' * 40)
print('Testing conditional_caster...')
print()


def conditional(*args: int) -> bool:
    return all(x != 0 for x in args)


def dividing_spell(*args: int) -> list[int]:
    return list(map(lambda x: 10 // x, args))


caster = conditional_caster(conditional, dividing_spell)
print('Testing with a true condition:')
print(caster(1, 2, 3, 4, 5))
print('Testing with a false condition:')
print(caster(0))

'***********************************************************************'

print('*' * 40)
print('Testing spell_sequence...')
print()


def prefix(*strings: str) -> list[str]:
    return list(map(lambda s: '*-* ' + s, strings))


def suffix(*strings: str) -> list[str]:
    return list(map(lambda s: s + ' *-*', strings))


sequ = spell_sequence([prefix, suffix])
print(sequ('str1', 'str2'))
