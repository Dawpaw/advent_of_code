# https://stuart.mchattie.net/posts/2025/12/04/aoc-2025-python-day-04/
# Had another solution but his was better
# reminded me that you  can use data structures. 
# And to use recursion too. 

class Grid2D():
    len_rows:int 
    len_cols:int
    def __init__(self) -> None:
        self.array:str = ""
        self.len_rows = 0
        self.len_cols = 0

    def start_grid(self, arrays_str:list[str]):
        self.len_rows = len(arrays_str)
        self.len_cols = len(arrays_str[0])

        self.array = "".join(arrays_str)

    def __getitem__(self, key):
        row, col = key
        if (row>=self.len_rows or row<0 or col>=self.len_cols or col<0):
            raise IndexError
        return self.array[row * self.len_rows + col]

    def __setitem__(self, key, value:str):
        row, col = key
        if (row>=self.len_rows or row<0 or col>=self.len_cols or col<0):
            raise IndexError
        self.array = self.array[:row * self.len_rows + col] + value + self.array[row * self.len_rows + col+1 :] 


    def print_grid(self):
        for i in range(self.len_rows):
            for j in range(self.len_cols):
                print(grid[i, j], end="")
            print()
    
    # This idea I got from the internet
    def get_adjacent(self, x:int, y:int)->list[str]:
        deltas = ((-1, -1), (-1, 0), (-1, 1),
                    (0, -1), (0, 1),
                    (1, -1), (1, 0), (1, 1))
        
        adjacents:list[str] = []
        for delta in deltas:
            try:
                adjacents.append(self[x+delta[0], y+delta[1]])
            except IndexError:
                pass
        
        return adjacents
    
    @property
    def size(self):
        return (self.len_rows, self.len_cols)
    


def read_input(file_path: str):
    with open(file_path, "r") as file:
        lines = file.readlines()
    return [line.strip() for line in lines]


def part_1(grid:Grid2D):
    count = 0
    rows, cols = grid.size
    for i in range(rows):
        for j in range(cols):
            ctn = grid.get_adjacent(i, j).count("@")
            if (ctn<4 and grid[i, j]=="@"):
                count += 1
    print(count)

def part_2(grid:Grid2D, count:int = 0):
    old_count = count
    rows, cols = grid.size
    for i in range(rows):
        for j in range(cols):
            ctn = grid.get_adjacent(i,j).count("@")
            if(ctn<4 and grid[i, j] == "@"):
                count += 1
                grid[i, j] = "."
    return count if old_count == count else part_2(grid, count)




if __name__=="__main__":
    input = read_input("2025/day_4_input.txt")
    grid = Grid2D()
    grid.start_grid(input)
    # part_1(grid)
    res = part_2(grid, 0)
    print(res)