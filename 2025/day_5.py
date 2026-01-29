def read_input(file_path: str):
    ranges = []
    ids = []
    with open(file_path, "r") as file:
        lines = file.readlines()
    flag = False
    for line in lines:
        if(line == "\n"):
            flag = True
            continue
        if(flag):
            ids.append(int(line.strip()))
            continue
        ranges.append(line.strip())
    return ranges, ids


def parse_ranges(ranges:list[str]):
    output_ranges = []
    for range in ranges:
        splitted = range.split("-")
        start, end = splitted
        output_ranges.append([int(start), int(end)])
    output_ranges.sort() # By default should sort by the starting value
    return output_ranges


def merge_ranges(ranges:list[list[str]]):
    """ Using what I remember from that algorithm 
    I learned in college 5 years ago"""
    stack = []
    stack.append(ranges[0])
    for range in ranges[1:]:
        last_range = stack.pop()
        if(range[0]<=last_range[1]):
            new_range = [last_range[0], max(last_range[1], range[1])]
            stack.append(new_range)
            continue
        stack.append(last_range)
        stack.append(range)
    return stack

def check_fresh(ids:list[int], ranges:list[list[int]]):
    return [id for id in ids if any([id>=start and id <= end for start, end in ranges])]

def amount_fresh_ids(fresh_ranges:list[list[int]]):
    vals = [end-start+1 for start, end in fresh_ranges]
    return sum(vals)


if __name__=="__main__":
    ranges, ids = read_input("2025/day_5_input.txt")
    ranges = parse_ranges(ranges)
    fresh_ranges = merge_ranges(ranges)
    fresh_ids = check_fresh(ids, fresh_ranges)
    result = len(fresh_ids)
    print(f"Part 1: {result}")
    amount_fresh = amount_fresh_ids(fresh_ranges)
    print(f"Part 2: {amount_fresh}")