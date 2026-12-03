from collections import Counter

def build_values_table() -> dict[str,dict[str,int]]: 
    values_map = {"r": 0, "o": 1, "y":2, "g":3, "b":4, "v":5}
    table:dict[str,dict[str,int]]= {}
    code = "roygbv"

    for letter in code: 
        sub_value: dict[str,int] = {}
        for sub_letter in code:
            mod_fun = (values_map[sub_letter] - values_map[letter]) % 6
            sub_value[sub_letter] = mod_fun if mod_fun != 0 else 6
        table[letter] = sub_value  

    return table

def next_letter_calculator(letter: str):
    code = "roygbv"
    i = code.find(letter)
    return code[(i-1) % len(code)]

lines = []
with open("2026/day_2/input.txt", "r") as input:
    lines = input.readlines()
    
input_code:str = lines[0].strip() 

field = build_values_table()
result = 0
current_letter = "r"
for next_letter in input_code:
    result += field[current_letter][next_letter] 
    current_letter = next_letter
print(f"Part 1: {result}")

# Part 2
# Lets try something different
# This is overly complicated and I don't even know why I did it like this
counted_appearances= Counter(input_code)
pre_result = sum([(counted_appearances[val] - 1) *6 for val in counted_appearances if (counted_appearances[val]>1)])
result = 0
initial_letter = "r"
current_letter =  "r"
nextes_letter = next_letter_calculator(initial_letter)
available_letters = list(counted_appearances.keys())
while(len(available_letters)>0): 
    letter_available = nextes_letter in available_letters
    while(not letter_available):   
        nextes_letter = next_letter_calculator(nextes_letter)
        letter_available = nextes_letter in available_letters
    result += field[current_letter][nextes_letter]

    available_letters.remove(current_letter)
    current_letter = nextes_letter
    nextes_letter = next_letter_calculator(current_letter) 
result += pre_result
print(f"Part 2: {result}")
