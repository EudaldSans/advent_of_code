


def validate_pattern(code: str, pattern: str) -> bool:
    for idx, char in enumerate(code):
        if char != '?' and char != pattern[idx % len(pattern)]:
            return False

    return True


def get_pattern(code: str) -> str:
    pattern_len = 1
    while pattern_len <= len(code):
        pattern = ['?']*pattern_len

        for idx, char in enumerate(code):
            if pattern[idx % len(pattern)] == '?':
                pattern[idx % len(pattern)] = char

            if char != '?' and char != pattern[idx % len(pattern)]:
                break

        if validate_pattern(code, ''.join(pattern)):
            return ''.join(pattern)

        pattern_len += 1

    return code

def main(filename: str):
    with open(filename, 'r') as f:
        bar_codes = [line.rstrip() for line in f.readlines()]

    length = 0
    for code in bar_codes:
        pattern = get_pattern(code)
        length += len(pattern)

        print(f'{code=} {pattern=}')

    print(length)

    final_code = ''.join(bar_codes)

    final_pattern = get_pattern(final_code)
    print(f'Final pattern:{len(get_pattern(final_code))}')


if __name__ == '__main__':
    main('barcodes.txt')