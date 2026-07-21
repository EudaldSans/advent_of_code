import re


def solve_base_operation(operation: str) -> str:
    operands = re.findall(r'\d+', operation)
    operators = re.findall(r'[+*\-/]', operation)

    operands = [int(operand) for operand in operands]

    result = operands[0]
    operation = zip(operands[1:], operators)

    for operand, operator in operation:
        match operator:
            case '+': result += operand
            case '-': result -= operand
            case '*': result *= operand
            case '/': result /= operand
            case _: raise ValueError(f'Unknown operator {operator}')

    return str(result)


def extract_and_solve_operation(match: re.Match) -> str:
    operation = match.group(0)
    operation = operation.strip("()")
    return solve_base_operation(operation)


def solve_operation(operation: str) -> str:
    basic_operation_re = r'\([\d+\-*/ ]+\)'
    while re.search(basic_operation_re, operation):
        operation = re.sub(basic_operation_re, extract_and_solve_operation, operation)

    return solve_base_operation(operation)


if __name__ == '__main__':
    print(solve_operation('1 + 2 * 3 + 4 * 5 + 6'))
    print(solve_operation('1 + (2 * 3) + (4 * (5 + 6))'))

    with open('homework.txt', 'r') as homework_file:
        operations = homework_file.readlines()

    result = sum([int(solve_operation(operation)) for operation in operations])
    print(f'The sum of all operations is: {result}')
