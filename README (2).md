# Sudoku CSP Solver

This project implements a Sudoku solver using Constraint Satisfaction Problem techniques.

## Features
- Backtracking Search
- Forward Checking
- AC-3 Algorithm
- Handles multiple difficulty levels
- Counts backtracking calls and failures

## Input Format
- Text file with 9 lines
- Each line has 9 digits (0-9)
- 0 represents empty cell

## Files
- easy.txt
- medium.txt
- hard.txt
- veryhard.txt

## How to Run
```bash
python sudoku_solver.py
```

## Output
- Solved Sudoku board
- Number of backtracking calls
- Number of failures

## Notes
- Easy puzzles require fewer backtracking steps
- Hard puzzles increase computation due to constraints

## Author
Haseeb Zahid
