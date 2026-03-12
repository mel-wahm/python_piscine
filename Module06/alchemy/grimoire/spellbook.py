def record_spell(spell_name: str, ingredients: str) -> str:
    from .validator import validate_ingredients
    validating = validate_ingredients(ingredients)
    if validating == f"{ingredients} - VALID":
        return f"Spell recorded: {spell_name} ({validating})"
    else:
        return f"Spell rejected: {spell_name} ({validating})"
