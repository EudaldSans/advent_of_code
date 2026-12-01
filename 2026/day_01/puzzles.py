import math


def main(file_name: str):
    with open(file_name, 'r') as f:
        item_ids = [int(line.rstrip('\n')) for line in f.readlines()]

    item_count = dict()

    for item_id in item_ids:
        if item_count.get(item_id):
            item_count[item_id] += 1

        else:
            item_count[item_id] = 1

    sorted_count = dict(sorted(item_count.items(), key=lambda item: item[1], reverse=True))
    sorted_ids = list(sorted_count.keys())

    three_most_common = sorted_ids[:3]
    three_least_common = sorted_ids[-3:]

    print(f'The three most common ids are {three_most_common}, '
          f'with a multiplication value of {math.prod(three_most_common)}')

    print(f'The three most common ids are {three_least_common}, '
          f'with a multiplication value of {math.prod(three_least_common)}')


if __name__ == '__main__':
    main('item_ids.txt')
