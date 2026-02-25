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
    for r in range(1, 10):
        for c in range(1, 10):
            val = grid[r-1][c-1]
            if val != 0:
                clauses.append([100*r + 10*c + val])

    # 2. Each cell must have at least one number (1-9)
    for r in range(1, 10):
        for c in range(1, 10):
            clauses.append([100*r + 10*c + v for v in range(1, 10)])

    # 3. Each cell must have at most one number (no duplicates)
    for r in range(1, 10):
        for c in range(1, 10):
            for v1 in range(1, 10):
                for v2 in range(v1 + 1, 10):
                    clauses.append([-(100*r + 10*c + v1), -(100*r + 10*c + v2)])

    # 4. Each digit must appear exactly once per row
    for r in range(1, 10):
        for v in range(1, 10):
            for c1 in range(1, 10):
                for c2 in range(c1 + 1, 10):
                    clauses.append([-(100*r + 10*c1 + v), -(100*r + 10*c2 + v)])

    # 5. Each digit must appear exactly once per column
    for c in range(1, 10):
        for v in range(1, 10):
            for r1 in range(1, 10):
                for r2 in range(r1 + 1, 10):
                    clauses.append([-(100*r1 + 10*c + v), -(100*r2 + 10*c + v)])

    # 6. Each 3x3 BLOCK must have unique numbers
    for v in range(1, 10):
        for br in range(3):
            for bc in range(3): 
                cells = []
                for r in range(3 * br + 1, 3 * br + 4):
                    for c in range(3 * bc + 1, 3 * bc + 4):
                        cells.append(100*r + 10*c + v)
                for i in range(len(cells)):
                    for j in range(i + 1, len(cells)):
                        clauses.append([-cells[i], -cells[j]])

    return clauses


def unit_propagation(clauses, assignment):
    changed = True
    while changed:
        changed = False
        # Buscamos una unidad: una cláusula de longitud 1
        unit_clauses = [c for c in clauses if len(c) == 1]
        for unit in unit_clauses:
            literal = unit[0]
            val = literal > 0  # True si es 115, False si es -115
            var = abs(literal)
            
            if var not in assignment:
                assignment[var] = val
                # Simplificamos el conjunto de cláusulas
                clauses = simplify(clauses, var, val)
                changed = True
                if clauses == -1: return -1, {} # Conflicto encontrado
                
    return clauses, assignment

def simplify(clauses, var, val):
    new_clauses = []
    for c in clauses:
        # Si el literal es True y está en la cláusula, la cláusula se satisface
        # (Si val es True busca var, si val es False busca -var)
        if (val and var in c) or (not val and -var in c):
            continue
        
        # Si el literal es False, lo quitamos de la cláusula
        new_c = [l for l in c if not ( (val and l == -var) or (not val and l == var) )]
        
        # Si una cláusula queda vacía, es una contradicción (UNSAT)
        if len(new_c) == 0:
            return -1
        new_clauses.append(new_c)
        
    return new_clauses

def dpll(clauses, assignment):
    # 1. Propagación de unidad
    clauses, assignment = unit_propagation(clauses, assignment)
    
    # 2. Casos base
    if clauses == -1: return False, None     # Conflicto
    if not clauses: return True, assignment   # Todas satisfechas
    
    # 3. Elegir una variable (Heurística: la primera que aparezca)
    # Tomamos la primera variable de la primera cláusula
    var = abs(clauses[0][0])
    
    # 4. Intento 1: Suponer que la variable es verdadera
    new_assignment = assignment.copy()
    new_assignment[var] = True
    res, sol = dpll(simplify(clauses, var, True), new_assignment)
    if res: return True, sol
    
    # 5. Intento 2: Suponer que la variable es falsa (Backtrack)
    new_assignment = assignment.copy()
    new_assignment[var] = False
    
    return dpll(simplify(clauses, var, False), new_assignment)



