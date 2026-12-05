def parse_input(filename):
    return [[x for x in line.strip('\r\n')] for line in open(filename, 'r')]

def count_squares(grid):
    squares = 0
    for y in range(0, len(grid)):
        for x in range(0, len(grid[0])):
            if grid[y][x] == '#':
                for x2 in range(x+1, len(grid[0])):
                    dx = x2 - x
                    if y + dx < len(grid) and x + dx < len(grid[0]):
                        if grid[y][x2] == "#" and grid[y + dx][x] == "#" and grid[y + dx][x2] == "#":
                            squares += 1
    return squares

def solve_part_one():
    return count_squares(parse_input("day3.txt"))

def count_squares_part_two(grid):
    squares = 0
    for y in range(0, len(grid)):
        for x in range(0, len(grid[0])):
            if grid[y][x] == '#':
                for x2 in range(x+1, len(grid[0])):
                    for y2 in range(y, len(grid)):
                        if grid[y2][x2] == "#":
                            dy = y2 - y
                            dx = x2 - x
                            if 0 <= y+dx < len(grid) and 0 <= x - dy < len(grid) and 0 <= y2+dx < len(grid) and 0 <= x2 - dy < len(grid):
                                if grid[y+dx][x-dy] == "#" and grid[y2+dx][x2-dy] == "#":
                                    squares += 1
    return squares

def solve_part_two():
    return count_squares_part_two(parse_input("day3.txt"))

if __name__ == "__main__":
    print(solve_part_one())
    print(solve_part_two())


