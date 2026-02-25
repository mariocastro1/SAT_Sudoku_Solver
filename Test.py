import Sudoku_functions as main_functions

# examples.sdm is a file with 9 sudokus, each one in a single line in, with 81 characters (0 for empty cells).
examples = main_functions.load_sudokus("sudoku_solver/Examples.sdm")


# Here we can choose which sudoku to solve, from 0 to 8 (9 examples in total).
# Example 9 (index 8) is an empty sudoku
# All these sudokus are satisfacible
Chosen_sudoku = 0

c = examples[Chosen_sudoku]
main_functions.solver(c)

# Example number 10 (index 9) is insatisfacible.
Chosen_sudoku = 9

c = examples[Chosen_sudoku]
main_functions.solver(c)

