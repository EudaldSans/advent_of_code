from typing import List, Tuple, Dict, Set
import re
from collections import defaultdict

food_re = re.compile(r'([a-z ]+)\(contains ([a-z ,]+)\)')


def parse_food(line: str) -> Tuple[List[str], List[str]]:
    matches = re.match(food_re, line)

    if matches is None:
        raise ValueError(f'Food {line} does not match food regex')

    ingredients = matches.groups()[0].strip().split(' ')
    allergens = matches.groups()[1].strip().split(', ')

    return ingredients, allergens


def sort_allergens(food_lines: List[str]) -> Dict[str, Set[str]]:
    processed_food = [parse_food(food) for food in food_lines]

    allergen_by_ingredients = defaultdict(set)

    for ingredients, allergens in processed_food:
        for allergen in allergens:
            allergen_by_ingredients[allergen].update(ingredients)

    for ingredients, allergens in processed_food:
        for allergen in allergens:
            allergen_by_ingredients[allergen].intersection_update(ingredients)

    return allergen_by_ingredients


def resolve_allergens(sorted_allergens: Dict[str, Set[str]]) -> Dict[str, str]:
    resolved_allergens = defaultdict(str)
    unresolved_allergens = sorted_allergens

    while len(unresolved_allergens) != 0:
        resolved_allergen = None

        for allergen, ingredient_set in unresolved_allergens.items():
            if len(ingredient_set) == 1:
                resolved_allergen = allergen
                break

        if not resolved_allergen:
            raise ValueError(f'Could not resolve any allergen from {unresolved_allergens}')

        resolved_allergens[resolved_allergen] = unresolved_allergens[resolved_allergen].pop()
        del unresolved_allergens[resolved_allergen]

        for allergen, ingredient_set in unresolved_allergens.items():
            ingredient_to_remove = resolved_allergens[resolved_allergen]
            if ingredient_to_remove in ingredient_set:
                ingredient_set.remove(resolved_allergens[resolved_allergen])

    return resolved_allergens


def main(filename: str):
    with open(filename, 'r') as f:
        food_lines = f.readlines()

    sorted_allergens = sort_allergens(food_lines)

    ingredients = list()
    for food in food_lines:
        ingredients.extend(parse_food(food)[0])

    dangerous_ingredients = set()

    for ingredient_set in sorted_allergens.values():
        dangerous_ingredients.update(ingredient_set)

    safe_ingredients = [ingredient for ingredient in ingredients if ingredient not in dangerous_ingredients]

    print (f'There are {len(safe_ingredients)} safe counts')

    resolved_allergens = resolve_allergens(sorted_allergens)

    resolved_allergens = dict(sorted(resolved_allergens.items(), key=lambda item: item[0]))

    print(",".join(resolved_allergens.values()))


if __name__ == '__main__':
    main('food_list.txt')
