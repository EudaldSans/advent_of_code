import re


def solve_base_operation(the_operation: str) -> str:
    operands = re.findall(r'\d+', the_operation)
    operators = re.findall(r'[+*\-/]', the_operation)

    operands = [int(operand) for operand in operands]

    result = operands[0]
    operation = zip(operands[1:], operators)

    for operand, operator in operation:
        match operator:
            case '*': result *= operand
            case _: raise ValueError(f'Unknown operator {operator}')

    return str(result)


def do_sum(match: re.Match) -> str:
    operation = match.group(0)
    multiplication_re = r'(\d+) \+ (\d+)'

    operand_1, operand_2 = re.match(multiplication_re, operation).groups()

    return str(int(operand_1) + int(operand_2))


def solve_sums(operation: str) -> str:
    multiplication_re = r'\d+ \+ \d+'

    while re.search(multiplication_re, operation):
        operation = re.sub(multiplication_re, do_sum, operation)

    return solve_base_operation(operation)


def extract_and_solve_operation(match: re.Match) -> str:
    operation = match.group(0)
    operation = operation.strip("()")
    return solve_sums(operation)


def solve_operation(operation: str) -> str:
    basic_operation_re = r'\([\d+\-*/ ]+\)'
    while re.search(basic_operation_re, operation):
        operation = re.sub(basic_operation_re, extract_and_solve_operation, operation)

    return solve_sums(operation)


if __name__ == '__main__':
    print(solve_operation('1 + 2 * 3 + 4 * 5 + 6') == '231')
    print(solve_operation('1 + (2 * 3) + (4 * (5 + 6))') == '51')
    print(solve_operation('5 + (8 * 3 + 9 + 3 * 4 * 3)') == '1445')
    print(solve_operation('5 * 9 * (7 * 3 * 3 + 9 * 3 + (8 + 6 * 4))') == '669060')
    print(solve_operation('((2 + 4 * 9) * (6 + 9 * 8 + 6) + 6) + 2 + 4 * 2') == '23340')

    with open('homework.txt', 'r') as homework_file:
        operations = homework_file.readlines()

    result = sum([int(solve_operation(operation)) for operation in operations])
    print(f'The sum of all operations is: {result}')
