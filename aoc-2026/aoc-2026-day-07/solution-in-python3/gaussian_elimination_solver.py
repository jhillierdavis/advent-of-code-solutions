import re

"""
AI (Copilot) prompt:

Write a python function that takes series of lines and a target label representing a coordinate (x,y) as input.

Each lines consists of a statement which can be one of the following 3 types of form:

1) Description of a location (x,y) coordinate e.g. A is at 10606,13707
2) Description of the relationship (x,y offset) between the labels for 2 coordinates e.g. B is +17,-161 from A
3) Description of the relationship between 3 labels, where the initial label is at a coordinate that is the midpoint between the subsequent coordinate labels e.g. SHOVEL is between F and C

Return the (x,y) coordinates of the target label by solving the set of simultaneous equations (described in the input lines).

Use plain Python, not external libraries, during the implementation e.g. implement a Guassian elimination approach.

Here are some example input lines, with a target label of SHOVAL:

A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

def gaussian_elimination(matrix):
    """
    Solve an augmented matrix using Gaussian elimination.
    Returns a list containing the value of each variable.
    """
    n_rows = len(matrix)
    n_cols = len(matrix[0]) - 1

    row = 0

    for col in range(n_cols):
        # Find pivot
        pivot = row
        while pivot < n_rows and abs(matrix[pivot][col]) < 1e-12:
            pivot += 1

        if pivot == n_rows:
            continue

        matrix[row], matrix[pivot] = matrix[pivot], matrix[row]

        # Normalize pivot row
        divisor = matrix[row][col]
        for c in range(col, n_cols + 1):
            matrix[row][c] /= divisor

        # Eliminate column from all other rows
        for r in range(n_rows):
            if r == row:
                continue

            factor = matrix[r][col]
            if abs(factor) < 1e-12:
                continue

            for c in range(col, n_cols + 1):
                matrix[r][c] -= factor * matrix[row][c]

        row += 1
        if row == n_rows:
            break

    solution = [0.0] * n_cols

    for r in range(n_rows):
        leading = None

        for c in range(n_cols):
            if abs(matrix[r][c]) > 1e-10:
                leading = c
                break

        if leading is not None:
            solution[leading] = matrix[r][-1]

    return solution


def clean_value(v, tol=1e-9):
    """
    Convert values that are effectively integers into int.
    Leave fractional values unchanged.
    """
    rounded = round(v)

    if abs(v - rounded) < tol:
        return int(rounded)

    return v


def solve_coordinates(lines, target):
    """
    Given a collection of coordinate constraints and a target label,
    return the target coordinates.

    Supported statements:

        A is at 10606,13707
        B is +17,-161 from A
        D is between E and B
    """

    labels = set()

    for line in lines:
        labels.update(re.findall(r"[A-Z]+", line))

    labels = sorted(labels)

    # Two variables per label: x and y
    var_index = {}

    for i, label in enumerate(labels):
        var_index[(label, "x")] = 2 * i
        var_index[(label, "y")] = 2 * i + 1

    num_vars = len(var_index)
    equations = []

    for line in lines:

        # Statement type 1 example: A is at 10606,13707
        m = re.fullmatch(
            r"([A-Z]+)\s+is\s+at\s+(-?\d+),(-?\d+)",
            line,
        )
        if m:
            label, x, y = m.groups()

            row = [0.0] * (num_vars + 1)
            row[var_index[(label, "x")]] = 1.0
            row[-1] = float(x)
            equations.append(row)

            row = [0.0] * (num_vars + 1)
            row[var_index[(label, "y")]] = 1.0
            row[-1] = float(y)
            equations.append(row)

            continue

        # Statement type 2 example: B is +17,-161 from A
        m = re.fullmatch(
            r"([A-Z]+)\s+is\s+([+-]?\d+),([+-]?\d+)\s+from\s+([A-Z]+)",
            line,
        )
        if m:
            label1, dx, dy, label2 = m.groups()

            row = [0.0] * (num_vars + 1)
            row[var_index[(label1, "x")]] = 1.0
            row[var_index[(label2, "x")]] = -1.0
            row[-1] = float(dx)
            equations.append(row)

            row = [0.0] * (num_vars + 1)
            row[var_index[(label1, "y")]] = 1.0
            row[var_index[(label2, "y")]] = -1.0
            row[-1] = float(dy)
            equations.append(row)

            continue

        # Statement type 3 example: D is between E and B
        m = re.fullmatch(
            r"([A-Z]+)\s+is\s+between\s+([A-Z]+)\s+and\s+([A-Z]+)",
            line,
        )
        if m:
            middle, left, right = m.groups()

            row = [0.0] * (num_vars + 1)
            row[var_index[(middle, "x")]] = 2.0
            row[var_index[(left, "x")]] = -1.0
            row[var_index[(right, "x")]] = -1.0
            equations.append(row)

            row = [0.0] * (num_vars + 1)
            row[var_index[(middle, "y")]] = 2.0
            row[var_index[(left, "y")]] = -1.0
            row[var_index[(right, "y")]] = -1.0
            equations.append(row)

            continue

        raise ValueError(f"Cannot parse line: {line}")

    solution = gaussian_elimination(equations)

    x = clean_value(solution[var_index[(target, "x")]])
    y = clean_value(solution[var_index[(target, "y")]])

    return (x, y)