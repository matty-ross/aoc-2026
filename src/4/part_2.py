def get_min_instructions(barcode: str) -> int:
    for size in range(1, len(barcode) + 1):
        for i in range(size):
            instructions = set(barcode[i::size])
            if len(instructions - {'?'}) > 1:
                break
        else:
            return size

    return len(barcode)


def main() -> None:
    with open('input.txt', 'r', encoding='utf-8') as file:
        barcode = ''
        for line in file:
            barcode += line.strip()
        
    count = get_min_instructions(barcode)

    print(count)


if __name__ == '__main__':
    main()
