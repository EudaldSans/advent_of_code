from typing import List, Tuple
import numpy as np
from copy import deepcopy


def calc_deck_score(deck: List[int]) -> int:
    multipliers = range(len(deck), 0, -1)

    return sum(np.multiply(deck, multipliers))


def run_game_round(deck_1: List[int], deck_2: List[int]) -> Tuple[List[int], List[int]]:
    card_1 = deck_1.pop(0)
    card_2 = deck_2.pop(0)

    if card_1 > card_2:
        deck_1.append(card_1)
        deck_1.append(card_2)
    elif card_2 > card_1:
        deck_2.append(card_2)
        deck_2.append(card_1)
    else:
        raise ValueError("Round ended in a draw")

    return deck_1, deck_2


def run_game(deck_1: List[int], deck_2: List[int]) -> int:
    while len(deck_1) != 0 and len(deck_2) != 0:
        deck_1, deck_2 = run_game_round(deck_1, deck_2)

    score_1 = calc_deck_score(deck_1)
    score_2 = calc_deck_score(deck_2)

    print(f'Score of the game is {max(score_1, score_2)}')

    if score_1 > 0:
        return 1
    else:
        return 2


def run_recursive_game_round(deck_1: List[int], deck_2: List[int]) -> Tuple[List[int], List[int]]:
    if len(deck_1) - 1 >= deck_1[0] and len(deck_2) - 1 >= deck_2[0]:
        card_1 = deck_1.pop(0)
        card_2 = deck_2.pop(0)

        sub_deck_1 = deepcopy(deck_1[:card_1])
        sub_deck_2 = deepcopy(deck_2[:card_2])

        winner = run_recursive_game(sub_deck_1, sub_deck_2)

        if winner == 1:
            deck_1.append(card_1)
            deck_1.append(card_2)
        elif winner == 2:
            deck_2.append(card_2)
            deck_2.append(card_1)
        else:
            raise ValueError(f"Unknown winner {winner}")

        return deck_1, deck_2

    else:
        return run_game_round(deck_1, deck_2)


def run_recursive_game(deck_1: List[int], deck_2: List[int]) -> int:
    checked_states_1 = set()
    checked_states_2 = set()

    while len(deck_1) != 0 and len(deck_2) != 0:
        state_1 = bytes(deck_1)
        state_2 = bytes(deck_2)

        if state_1 in checked_states_1 or state_2 in checked_states_2:
            return 1

        checked_states_1.add(state_1)
        checked_states_2.add(state_2)

        deck_1, deck_2 = run_recursive_game_round(deck_1, deck_2)

    score_1 = calc_deck_score(deck_1)
    score_2 = calc_deck_score(deck_2)

    print(f'Score of the recursive game is {max(score_1, score_2)}')

    if score_1 > 0:
        return 1
    else:
        return 2


def process_deck(deck_text: str) -> List[int]:
    deck_lines = deck_text.split('\n')
    return [int(value.strip()) for value in deck_lines[1:]]


def main(deck_file: str):
    with open(deck_file, 'r') as f:
        decks = f.read()

    deck_1, deck_2 = decks.split('\n\n')

    deck_1 = process_deck(deck_1)
    deck_2 = process_deck(deck_2)

    run_game(deepcopy(deck_1), deepcopy(deck_2))
    run_recursive_game(deck_1, deck_2)


if __name__ == '__main__':
    main('decks.txt')
