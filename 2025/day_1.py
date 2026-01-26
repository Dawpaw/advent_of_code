class ModuloCounter:
    total:int
    password: int

    def __init__(self, total:int = 0) -> None:
        self.total = (total)%100
        self.password = 0


    def __iadd__(self, value):
        tmp_sum = self.total + value
        ticks = abs(tmp_sum//100)
        self.total = tmp_sum%100
        # if(self.total == 0):
            # self.password += 1
        self.password += ticks
        return self

    def __repr__(self) -> str:
        return f"Mod Val:\t{self.total}\nPass Val:\t{self.password}"

def read_number(line: str):
    sign = 1
    if line[0] == "L":
        sign = -1
    return int(line[1:]) * sign


if __name__=="__main__":
    lines = []
    with open("2025/day_1_input.txt", "r") as input:
        lines = input.readlines()
    
    lines = [read_number(line) for line in lines]

    # lines = [-51, -99]

    counter = ModuloCounter(50)

    for line in lines:
        counter += line
    
    print(counter)

