"""
In this module the idea is to have all the functions related 
to the Sudoku solver, including loading sudokus, formatting them
and interpreting the results from the SAT solver. 
This way, the main solver file can focus on the overall flow and formatting.
"""


from SAT_functions import  sudoku_to_cnf, dpll


def empty_desk():
    return [[0 for _ in range(9)] for _ in range(9)]


def load_sudokus(filename):
    sudokus = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            desk = []
            for i in range(0, 81, 9):
                row = []
                for c in line[i:i+9]:
                    row.append(int(c))
                desk.append(row)
            sudokus.append(desk)
    return sudokus


#It receives a Sudoku puzzle in List of Lists format, 
# and returns a string that is more visible to the user when printed.
def sudoku_formatter(desk):
    lines = []
    for i, row in enumerate(desk):
        line = ""
        for j, num in enumerate(row):
            if num == 0:
                line += ". "
            else:
                line += str(num)
                line += " "
            if j in [2, 5]:
                line += "|"
        lines.append(line)
        if i in [2, 5]:
            lines.append("--------------------")
    return "\n".join(lines)


def interpret_assignment(assignment):
    solved_grid = empty_desk()
    for var, val in assignment.items():
        if val:
            s_var = str(var)
            if len(s_var) == 3:
                r = int(s_var[0]) - 1
                c = int(s_var[1]) - 1
                v = int(s_var[2])
                solved_grid[r][c] = v
                
    return solved_grid

#This is the main function that receives a Sudoku puzzle in List of Lists format,
# converts it to CNF, solves it using DPLL and prints the result in a user-friendly format.
def solver(initial_grid):
    input_data = initial_grid
    
    clauses = sudoku_to_cnf(input_data)
    
    result, assignment = dpll(clauses, {})
    
    if result:
        print(sudoku_formatter(interpret_assignment(assignment)))
        print("\n" + "SATISFIABLE")
        
    else:
        print("UNSATISFIABLE")

