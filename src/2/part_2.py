from collections import Counter


COLORS = 'roygbv'


best_colors = {}
for index_from, color_from in enumerate(COLORS):
    best_colors[color_from] = []
    for index_to, color_to in enumerate(COLORS):
        best_color = COLORS[(index_from - index_to) % len(COLORS)]
        best_colors[color_from].append(best_color)


def main() -> None:
    with open('input.txt', 'r', encoding='utf-8') as file:
        program = Counter(file.readline().strip())

    distance = 0
    current_color_index = 0

    while program:
        from_color = COLORS[current_color_index]
        for index, best_color in enumerate(best_colors[from_color]):
            if best_color in program:
                program -= Counter(best_color)
                d = 6 - index
                current_color_index = (current_color_index + d) % len(COLORS)
                distance += d
                break

    print(distance)


if __name__ == '__main__':
    main()
