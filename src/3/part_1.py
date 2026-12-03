def count_squares(grid: list[str], x: int, y: int , max_size: int) -> int:
    count = 0
    for size in range(1, max_size):
        try:
            conditions = [
                grid[y][x] == '#',
                grid[y][x + size] == '#',
                grid[y + size][x] == '#',
                grid[y + size][x + size] == '#',
            ]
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
