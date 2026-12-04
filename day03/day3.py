def parse_input(filename):
    return [[x for x in line.strip('\r\n')] for line in open(filename, 'r')]

def count_squares(grid):
    squares = 0
    for row in range(0, len(grid)):
        for col in range(0, len(grid[0])):
            if grid[row][col] == '#':
                for elt in range(col+1, len(grid[0])):
                    delta = elt - col
                    if row + delta < len(grid) and col + delta < len(grid[0]):
                        if grid[row][elt] == "#" and grid[row + delta][col] == "#" and grid[row + delta][elt] == "#":
                            squares += 1
    return squares

def solve_part_one():
    return count_squares(parse_input("day3.txt"))

def solve_part_two():
    pass

if __name__ == "__main__":
    print(solve_part_one())
    print(solve_part_two())

