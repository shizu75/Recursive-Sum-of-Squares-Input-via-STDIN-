# Recursive Sum of Squares (Input via STDIN)

## Project Overview
This project implements a **recursive Python program** that reads multiple test cases from standard input and computes the **sum of squares of non-negative integers** for each test case. Negative numbers are ignored, and recursion is used instead of loops to solve the problem.

The program is designed in a **functional and recursive style**, making it suitable for:
- Competitive programming
- Algorithm practice
- Understanding recursion and input parsing
- Coding challenge platforms (stdin/stdout based)

---

## Problem Description
For each test case:
1. Read a line containing an integer `N` (count of numbers).
2. Read the next line containing `N` space-separated integers.
3. Compute the sum of squares of **only non-negative integers**.
4. Print the result.

---

## Key Features
- Fully recursive solution (no loops for computation)
- Handles multiple test cases
- Ignores negative numbers
- Uses standard input (`stdin`) and output (`stdout`)
- Memory-efficient and concise

---

## How the Program Works

### 1. Input Handling
- Reads all input lines using `sys.stdin.read()`
- Processes input in pairs:
  - One line for count (not explicitly used)
  - One line for the list of numbers

---

### 2. Recursive Sum Calculation
Function: `sum_of_squares(numbers, index, total)`

Logic:
- Base case: stop recursion when index exceeds list length
- Convert current value to integer
- If value ≥ 0 → add square to total
- Otherwise → skip value
- Recurse to next index

---

### 3. Recursive Test Case Processing
Function: `process_input(index, results)`

Logic:
- Processes test cases two lines at a time
- Calls `sum_of_squares()` for each test case
- Accumulates results as newline-separated output
- Stops recursion when all input lines are processed

---

## Input Format
T
N1
a1 a2 a3 ... aN1
N2
b1 b2 b3 ... bN2
...


Each line represents the sum of squares for one test case.

---

## Example

### Input


2
4
1 -2 3 4
3
-1 -2 -3


### Output


26
0


Explanation:
- Test Case 1: 1² + 3² + 4² = 26
- Test Case 2: All values are negative → sum = 0

---

## Technologies Used
- Python 3
- Recursion
- Standard Input / Output (`sys.stdin`, `sys.stdout`)

---

## Strengths of This Approach
- Clean recursive logic
- No dependency on loops for computation
- Suitable for coding challenge platforms
- Easy to test with redirected input

---

## Limitations
- Recursion depth depends on input size
- No explicit validation for malformed input
- Assumes correct input format

---

## Possible Enhancements
- Add input validation
- Convert recursion to tail-recursive optimization (conceptual)
- Support very large inputs using iterative alternatives
- Improve error handling

---

## Use Cases
- Coding competitions
- Algorithm and recursion practice
- Interview preparation
- Educational demonstrations

---

## Author Notes
This project emphasizes **recursive problem-solving and clean input parsing**, making it ideal for demonstrating mastery of recursion and functional thinking in Python.

---
