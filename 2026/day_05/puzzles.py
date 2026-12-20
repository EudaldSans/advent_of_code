import sys
from itertools import product
from typing import List, Tuple
from enum import Enum


class Operation(Enum):
    BKSP = 1
    OCT = 2
    SWP = 3
    DIV = 4
    MUL = 5
    DIG = 6
    ERR = 7


def get_button_op(button:str) -> Operation:
    button = button[1:-1]

    if button == 'bksp':
        return Operation.BKSP
    elif button == 'oct':
        return Operation.OCT
    elif '->' in button:
        return Operation.SWP
    elif '*' in button:
        return Operation.MUL
    elif '/' in button:
        return Operation.DIV
    elif button.isdigit():
        return Operation.DIG
    else:
        raise ValueError(f'Invalid button {button}')

def apply_button_op(button: Operation, button_text: str, timer:int) -> int:
    button_text = button_text[1:-1]
    new_timer = timer

    match button:
        case Operation.BKSP:
            new_timer = timer // 10
        case Operation.OCT:
            new_timer = int(oct(timer)[2:])
        case Operation.SWP:
            a, b = button_text.split('->')
            new_timer = int(str(timer).replace(a, b))
        case Operation.DIV:
            new_timer = timer // int(button_text[1:])
        case Operation.MUL:
            new_timer = timer * int(button_text[1:])
        case Operation.DIG:
            new_timer = int(str(timer) + button_text)
        case _:
            raise ValueError(f'Invalid button {button_text}')

    if len(str(new_timer)) <= 4:
        timer = new_timer

    return timer


class Microwave:
    def __init__(self):
        self.timer = 0

    def press_button(self, button: Operation, button_text: str) -> None:
        self.timer = apply_button_op(button, button_text, self.timer)


def main(filename: str):
    with open(filename, 'r') as f:
        buttons = [(get_button_op(button), button) for button in f.readline().split(' ')]

    combos = list()
    combos.extend([[button] for button in buttons])
    combos.extend(list(product(buttons, repeat = 2)))
    combos.extend(list(product(buttons, repeat = 3)))

    results = set()

    for combo in combos:
        microwave = Microwave()
        for button_op, button_text in combo:
            microwave.press_button(button_op, button_text)

        results.add(microwave.timer)

    print(f'The sum of every number reachable with at most three presses is: {sum(results)}')

    results.clear()
    current_numbers = {0}

    while True:
        next_numbers = set()
        for number in current_numbers:
            for button_op, button_text in buttons:
                new_result = apply_button_op(button_op, button_text, number)
                if new_result not in results:
                    results.add(new_result)
                    next_numbers.add(new_result)

        if len(next_numbers) == 0:
            break

        current_numbers = next_numbers

    print(f'The sum of every number reachable with at most four presses is: {sum(results)}')


if __name__ == '__main__':
    main('microwave_buttons.txt')
