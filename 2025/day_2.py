def read_input(file_path: str):
    with open(file_path, "r") as file:
        line = file.readlines()
    line = line[0]
    ranges = line.split(",")
    ranges_splttled = [r.split("-") for r in ranges]
    ranges_splttled = [(int(r[0]), int(r[1])) for r in ranges_splttled]
    return ranges_splttled

def detect_invalid(id:int):
    # Detect if ID is invalid
    # True = Id is invalid
    id_str = str(id)
    id_len = len(id_str)
    if (id_len%2!=0):
        return False
    mid_point = id_len // 2
    left = 0
    right = mid_point
    while(left < mid_point):
        if(id_str[left]!= id_str[right]):
            return False
        left += 1
        right += 1
    return True

def detect_repeating_substring(id:int) -> bool:
    # If the string is composed of repeating strings, by concatenating the 
    # string with itself and remove the first and last characters, the 
    # string should be contained in the concatenated string
    id_str = str(id)
    concatenated = (id_str + id_str)[1:-1]
    return id_str in concatenated


def find_invalid_in_range(start: int, finish: int):
    invalids = []
    for i in range(start, finish + 1):
        if(detect_repeating_substring(i)):
            invalids.append(i)
    return invalids


if __name__ == '__main__':

    ranges = read_input("2025/day_2_input.txt")
    invalids = []
    for r in ranges:
        temp_invalid = find_invalid_in_range(r[0], r[1])
        invalids.extend(temp_invalid)

    result = sum(invalids)
    print(result)