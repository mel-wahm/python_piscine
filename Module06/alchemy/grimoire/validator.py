def sample_split(string):
    word = ""
    words = []

    for char in string:
        if char != " ":
            word += char
        elif char == " ":
            words += [word]
            word = ""
    words += [word]
    return words


def validate_ingredients(ingredients: str) -> str:
    valids = ["fire", "air", "earth", "water"]
    splitted_ingredients = sample_split(ingredients)
    for ing in splitted_ingredients:
        if ing not in valids:
            return f"{ingredients} - INVALID"
    return f"{ingredients} - VALID"
