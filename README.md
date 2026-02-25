# SAT Sudoku Solver

Project carried out for the subject Introduction to SAT solvers, at Humboldt University of Berlin in computer science by Mario Castro García.

### Project idea:
The initial idea of ​​this project was to use Python 3 to create a Sudoku solving algorithm using backtracking from SAT clauses obtained from an initial board that has been searched online, but which can be any new Sudoku board added.
###
---

## Modules:

This project runs using the following four files:

### Examples.sdm: 
This file simply contains all the examples used later in the tests. These examples are 10 different Sudoku puzzles, each on a separate line of the file.

### SAT_functions.py:
In this module the idea is to have all the functions related to the SAT solver (DPLL) and the conversion from an initial Sudoku to CNF. This way, the main solver file can focus on the overall flow and formatting.

### Sudoku_functions:
In this module the idea is to have all the functions related to the Sudoku solver, including loading sudokus, formatting them and interpreting the results from the SAT solver. This way, the main solver file can focus on the overall flow and formatting.

### Test.py:
In this module, the functions have been tested and are finally used to clearly explain how the created tools work.

###
---

### Important:
All functions are explained with comments in the corresponding modules, in case you want to understand how the project works internally.
