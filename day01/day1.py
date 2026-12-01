def parse_input(filename):
    return [int(line.strip("\r\n")) for line in open(filename, 'r')]

def find_three_most_common(input_sequence):
    counts = []
    sequence_members = set(input_sequence)
    for member in sequence_members:
        counts.append((member, input_sequence.count(member)))
    counts = sorted(counts, key=lambda x: x[1])
    return counts[-1][0] * counts[-2][0] * counts[-3][0]

def solve_part_one():
    return find_three_most_common(parse_input("day1.txt"))

def find_three_least_common(input_sequence):
    counts = []
    sequence_members = set(input_sequence)
    for member in sequence_members:
        counts.append((member, input_sequence.count(member)))
    counts = sorted(counts, key=lambda x: x[1])
    return counts[0][0] * counts[1][0] * counts[2][0]


def solve_part_two():
    return find_three_least_common(parse_input("day1.txt"))

if __name__ == "__main__":
    print(solve_part_one())
    print(solve_part_two())