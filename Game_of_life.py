import time

def check_living_neighbours(x : int, y : int, living_cells : set) -> int:
    number_of_living_cells = 0
    x_checks = [x-1, x, x+1]
    y_checks = [y-1, y, y+1]

    for i in range(len(x_checks)):
        for j in range(len(y_checks)):
            if i != 1 or j != 1:  
                if (x_checks[i], y_checks[j]) in living_cells:
                    number_of_living_cells += 1
    return number_of_living_cells

def update_cell(living_cells : set, x : int, y : int) -> bool:
    number_of_living_neighbours = check_living_neighbours(x, y, living_cells)

    if (x, y) in living_cells:
        if number_of_living_neighbours >= 2 and number_of_living_neighbours <=3:
            return True
        else:
            return False
    else:
        if number_of_living_neighbours == 3:
            return True
        else:
            return False

def next_generation(living_cells: set) -> set:
    new_generation_set = set()
    for cell in living_cells:
        x = cell[0]
        y = cell[1]
        x_checks = [x-1, x, x+1]
        y_checks = [y-1, y, y+1]
        for i in range(len(x_checks)):
            for j in range(len(y_checks)):
                if update_cell(living_cells, (x_checks[i]), y_checks[j]):
                    new_generation_set.add((x_checks[i], y_checks[j]))
    return new_generation_set

def run_simulator(simulations : int, living_cells : set) -> set:
    result = living_cells.copy()
    for i in range(0, simulations):
        result = next_generation(result)
    return result

def find_min(living_cells : set, key : str) -> int:
    if key == "x":
        i = 0
    if key == "y":
        i = 1
    min_key = next(iter((living_cells)))[i]
    for cell in living_cells:  
        key_search = cell[i]
        if key_search < min_key:
            min_key = key_search
    return min_key

def find_max(living_cells : set, key : str) -> int:
    if key == "x":
        i = 0
    if key == "y":
        i = 1
    max_key = next(iter((living_cells)))[i]
    for cell in living_cells:  
        key_search = cell[i]
        if key_search > max_key:
            max_key = key_search
    return max_key

def print_grid(living_cells : set) -> None:
    board = f""
    for i in range(0, 30):
        row = f""
        for j in range(0, 30):
            if (j, i) in living_cells:
                row += "■ "
            else:
                row += "□ "
        board += "\n" + row
    return board

def main():
    living_cells = {
    (16, 15),
    (18, 16),
    (15, 17),
    (16, 17),
    (19, 17),
    (20, 17),
    (21, 17)
}
    result = living_cells
    for i in range(200):
        result = run_simulator(i, result)
        print(print_grid(result))
        time.sleep(0.2)

main()
    