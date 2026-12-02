from collections import Counter


def main() -> None:
    ids = []

    with open('input.txt', 'r', encoding='utf-8') as file:
        for line in file:
            ids.append(line.strip())

    product = 1
    for item, count in Counter(ids).most_common()[:-4:-1]:
        product *= int(item)

    print(product)


if __name__ == '__main__':
    main()
