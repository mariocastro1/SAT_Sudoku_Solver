"""
In this module the idea is to have all the functions related 
to the SAT solver (DPLL) and the conversion from an initial Sudoku to CNF. 
This way, the main solver file can focus on the overall flow and formatting.
"""

#sudoku_to_cnf(grid): recieves a "grid" variable as the initial sudoku.
# It returns a list of clauses in CNF format that represent the Sudoku constraints.
def sudoku_to_cnf(grid):
    clauses = []

    # 1. Predefine values
    for rows in range(1, 10):
        for columns in range(1, 10):
            values = grid[rows-1][columns-1]
            if values != 0:
                clauses.append([100*rows + 10*columns + values])

    # 2. Each cell must have at least one number (1-9)
    for rows in range(1, 10):
        for columns in range(1, 10):
            clauses.append([100*rows + 10*columns + val for val in range(1, 10)])

    # 3. Each cell must have at most one number (no duplicates)
    for rows in range(1, 10):
        for columns in range(1, 10):
            for v1 in range(1, 10):
                for v2 in range(v1 + 1, 10):
                    clauses.append([-(100*rows + 10*columns + v1), -(100*rows + 10*columns + v2)])

    # 4. Each digit must appear exactly once per row
    for rows in range(1, 10):
        for val in range(1, 10):
            for c1 in range(1, 10):
                for c2 in range(c1 + 1, 10):
                    clauses.append([-(100*rows + 10*c1 + val), -(100*rows + 10*c2 + val)])

    # 5. Each digit must appear exactly once per column
    for columns in range(1, 10):
        for val in range(1, 10):
            for r1 in range(1, 10):
                for r2 in range(r1 + 1, 10):
                    clauses.append([-(100*r1 + 10*columns + val), -(100*r2 + 10*columns + val)])

    # 6. Each 3x3 BLOCK must have unique numbers
    for val in range(1, 10):
        for br in range(3):
            for bc in range(3): 
                cells = []
                for rows in range(3 * br + 1, 3 * br + 4):
                    for columns in range(3 * bc + 1, 3 * bc + 4):
                        cells.append(100*rows + 10*columns + val)
                for i in range(len(cells)):
                    for j in range(i + 1, len(cells)):
                        clauses.append([-cells[i], -cells[j]])

    return clauses


def unit_propagation(clauses, assignment):
    changed = True
    while changed:
        changed = False
        # Look for a unit: a clause of length 1
        unit_clauses = [columns for columns in clauses if len(columns) == 1]
        for unit in unit_clauses:
            literal = unit[0]
            values = literal > 0  # True si es 115, False si es -115
            var = abs(literal)
            
            if var not in assignment:
                assignment[var] = values
                # Simplify the set of clauses
                clauses = simplify(clauses, var, values)
                changed = True
                if clauses == -1: return -1, {} # Conflict found
                
    return clauses, assignment

def simplify(clauses, var, values):
    new_clauses = []
    for columns in clauses:
        # If the literal is True and is in the clause, the clause is satisfied
        # (If values is True look for var, if values is False look for -var)
        if (values and var in columns) or (not values and -var in columns):
            continue
        
        # If the literal is False, remove it from the clause
        new_c = [l for l in columns if not ( (values and l == -var) or (not values and l == var) )]
        
        # If a clause becomes empty, it is a contradiction (UNSAT)
        if len(new_c) == 0:
            return -1
        new_clauses.append(new_c)
        
    return new_clauses

def dpll(clauses, assignment):
    # 1. Unit propagation
    clauses, assignment = unit_propagation(clauses, assignment)
    
    # 2. Base cases
    if clauses == -1: return False, None     # Conflict
    if not clauses: return True, assignment   # All satisfied
    
    # 3. Choose a variable (Heuristic: the first one that appears)
    # Take the first variable from the first clause
    var = abs(clauses[0][0])
    
    # 4. Attempt 1: Suppose the variable is true
    new_assignment = assignment.copy()
    new_assignment[var] = True
    res, sol = dpll(simplify(clauses, var, True), new_assignment)
    if res: return True, sol
    
    # 5. Attempt 2: Suppose the variable is false (Backtrack)
    new_assignment = assignment.copy()
    new_assignment[var] = False
    
    return dpll(simplify(clauses, var, False), new_assignment)

