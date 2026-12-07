import re
from z3 import Int, Solver, sat,  Real

"""
Z3-based solver for determining coordinates of labeled points based on given instructions.

See https://github.com/z3prover/z3

python3 -m pip install z3-solver
"""

def x_for_z3(name):
    return Real(f'{name}_x')


def y_for_z3(name):
    return Real(f'{name}_y')


def get_populated_solver(lines: list[str]) -> Solver:
    solver = Solver()
    re_at = re.compile(r"^([A-Z]+) is at (-?\d+),(-?\d+)$")
    re_from = re.compile(r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$")
    re_between = re.compile(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$")

    for line in lines:
        if not line:
            continue

        if m := re_at.match(line):
            name, x_val, y_val = m.group(1), int(m.group(2)), int(m.group(3))
            solver.add(x_for_z3(name) == x_val, y_for_z3(name) == y_val)

        elif m := re_from.match(line):
            dst, dx, dy, src = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
            solver.add(x_for_z3(dst) == x_for_z3(src) + dx, y_for_z3(dst) == y_for_z3(src) + dy)

        elif m := re_between.match(line):
            mid, a, b = m.group(1), m.group(2), m.group(3)
            solver.add(2 * x_for_z3(mid) == x_for_z3(a) + x_for_z3(b), 2 * y_for_z3(mid) == y_for_z3(a) + y_for_z3(b))

        else:
            raise ValueError(f"Unrecognized instruction: {line}")

    return solver


def solve_coordinates(lines: list[str], target_label='SHOVEL') -> tuple[int, int]:     
    # Use Z3 solver to determine the coordinates of the target label based on the instructions (of 3 types)
    s = get_populated_solver(lines)
    if s.check() != sat:
        raise RuntimeError("No satisfiable assignment found")
    m = s.model()

    #logger.debug(f"Target label {target_label}")
    target_label_x = x_for_z3(target_label)
    target_label_y = y_for_z3(target_label)
    ans = m[target_label_x], m[target_label_y]
    return int(ans[0].as_long()), int(ans[1].as_long())