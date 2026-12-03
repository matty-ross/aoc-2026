def count_squares(grid: list[str], x: int, y: int , max_size: int) -> int:
    count = 0
    for size in range(1, max_size):
        for i in range(size):
            try:
                conditions = []
                conditions.append(grid[y][x + i] == '#')
                conditions.append(grid[y + i][x + size] == '#')
                conditions.append(grid[y + size - i][x] == '#')
                conditions.append(grid[y + size][x + size - i] == '#')
                if all(conditions):
                    count += 1
            except IndexError:
                pass
    
    return count


def main() -> None:
    grid = []
    with open('input.txt', 'r', encoding='utf-8') as file:
        for line in file:
            grid.append(line.strip())

    width = len(grid[0])
    height = len(grid)
    max_size = min(width, height)

    count = 0
    for y in range(height):
        for x in range(width):
            count += count_squares(grid, x, y, max_size)

    print(count)


if __name__ == '__main__':
    main()
