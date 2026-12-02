COLORS = 'roygbv'


color_distances = {}
for index_from, color_from in enumerate(COLORS):
    color_distances[color_from] = {}
    for inedx_to, color_to in enumerate(COLORS):
        distance = (inedx_to - index_from) % len(COLORS)
        color_distances[color_from][color_to] = distance or len(COLORS)


def main() -> None:
    distance = 0
    
    current_color_index = 0
    with open('input.txt', 'r', encoding='utf-8') as file:
        for instruction in file.readline().strip():
            from_color = COLORS[current_color_index]
            to_color = instruction
            d = color_distances[from_color][to_color]
            current_color_index = (current_color_index + d) % len(COLORS)
            distance += d

    print(distance)


if __name__ == '__main__':
    main()
