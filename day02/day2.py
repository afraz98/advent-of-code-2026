path = "roygbv"

def parse_input(filename):
    return [line.strip("\r\n") for line in open(filename, 'r')][0]

def pop(string: str, index: int):
    return string[index], string[:index] + string[index + 1:]

def solve_part_one():
    position = 0
    total_distance_traveled = 0
    for instruction in parse_input("day2.txt"):
        distance_traveled = 0
        if path[position] == instruction:
            total_distance_traveled += 6
            continue
        while path[position] != instruction:
            position = (position + 1) % len(path)
            distance_traveled += 1
        total_distance_traveled += distance_traveled
    return total_distance_traveled

def solve_part_two():
    instructions = parse_input("day2.txt")
    cur_position = 0
    total_distance_traveled = 0

    while instructions != "":
        for position in reversed(range(1, len(path)+1)):
            idx = (cur_position + position) % len(path)
            if path[idx] in instructions:
                instructions = instructions[:instructions.index(path[idx])] + instructions[instructions.index(path[idx]) + 1:]
                total_distance_traveled += position
                cur_position = (cur_position + position) % len(path)
                break
    return total_distance_traveled

if __name__ == "__main__":
    print(solve_part_one())
    print(solve_part_two())

