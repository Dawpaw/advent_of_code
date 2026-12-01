# from collections import Counter
if __name__ == "__main__": 
    lines = []
    with open("2026/day_1/input.txt", "r") as input:
        lines = input.readlines()
        lines = [int(line.strip()) for line in lines]

    result_dict = {} 
    for line in lines:
        result_dict[line]  = result_dict.get(line, 0) + 1
    ordered_dict = dict(sorted(result_dict.items(), key=lambda x: x[1],  reverse=True))

    # Boring solution:
    # counted_dict = Counter(lines)
    # counted_dict.most_common(3)

    result_part_1 = 1
    result_part_2 = 1
    ordered_list = tuple(ordered_dict.keys())
    for i in range(3): 
        result_part_1 *= int(ordered_list[i])
        result_part_2 *= int(ordered_list[len(ordered_list) - i - 1])
    print(result_part_1)
    print(result_part_2)

