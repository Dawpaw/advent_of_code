def read_input(file_path: str):
    with open(file_path, "r") as file:
        lines = file.readlines()
    return [line.strip() for line in lines]

def find_max(bank:str)-> int:
    int_list = [int(s) for s in bank]
    max_val = max(int_list)
    max_idx = int_list.index(max_val)
    # Search after or before
    if max_idx < len(bank)-1:
        sec_max = max(int_list[max_idx+1:])
        return int(f"{max_val}{sec_max}")
    
    sec_max = max(int_list[:max_idx])
    return int(f"{sec_max}{max_val}")

# A better solution using lexicographycally largest subset 
# I found online
def find_max_joltage(banks: list[int], size:int)->int:
    new_bank = banks.copy()
    joltage = 0

    while size>0:
        size -= 1
        # Choose the maximum in a window
        chosen_digit = max(new_bank[:len(new_bank)-size])
        joltage += chosen_digit * (10**size)
        idx = new_bank.index(chosen_digit)
        new_bank = new_bank[idx+1:]

    return joltage


if __name__=="__main__":
    banks = read_input("2025/day_3_input.txt")
    batteries = [find_max(bank) for bank in banks]
    banks_2 = [[int(d) for d in line] for line in banks]
    res = sum(find_max_joltage(bank,12) for bank in banks_2)
    print(res)