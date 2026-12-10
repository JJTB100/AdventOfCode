import regex as re
import sympy as sp

with (open("2026/input.in", "r")) as f:
    lines = f.readlines()

regex = r"(?P<subject_at>[A-Z]+) is at (?P<c1>\d+),(?P<c2>\d+)|(?P<subject_between>[A-Z]+) is between (?P<n1>[A-Z]+) and (?P<n2>[A-Z]+)|(?P<subject_from>[A-Z]+) is (?P<d1>[+-]\d+),(?P<d2>[+-]\d+) from (?P<relative>[A-Z]+)"

matches = list(re.finditer(regex, "\n".join(lines)))

names = set()
equations = []


def addEquation(terms, coord):
    coefficients = {}
    for name, coefficient in terms:
        names.add(name)
        coefficients[name] = coefficients.get(name, 0) + coefficient
    equations.append(
        ({name: value for name, value in coefficients.items() if value}, coord)
    )


for match in matches:
    if match.group("subject_at"):
        subject = match.group("subject_at")
        addEquation(
            [(subject, 1)],
            (int(match.group("c1")), int(match.group("c2"))),
        )
    elif match.group("subject_between"):
        addEquation(
            [
                (match.group("subject_between"), 2),
                (match.group("n1"), -1),
                (match.group("n2"), -1),
            ],
            (0, 0),
        )
    elif match.group("subject_from"):
        addEquation(
            [
                (match.group("subject_from"), 1),
                (match.group("relative"), -1),
            ],
            (int(match.group("d1")), int(match.group("d2"))),
        )

sorted_names = sorted(names)
indexes = {name: index for index, name in enumerate(sorted_names)}
matrix_entries = {
    (row, indexes[name]): coefficient
    for row, (terms, _) in enumerate(equations)
    for name, coefficient in terms.items()
}
matrix = sp.SparseMatrix(len(equations), len(names), matrix_entries)
variables = tuple(sp.symbols(f"v0:{len(names)}"))

axis_solutions = []
for axis in (0, 1):
    rhs = sp.Matrix([coord[axis] for _, coord in equations])
    solutions = sp.linsolve((matrix, rhs), variables)
    if not solutions:
        raise ValueError("Inconsistent coordinate instructions")
    axis_solutions.append(next(iter(solutions)))

known = {}
form_groups = {}
for index, name in enumerate(sorted_names):
    coord = tuple(sp.simplify(solution[index]) for solution in axis_solutions)
    form_groups.setdefault(coord, set()).add(name)

    if all(not value.free_symbols for value in coord):
        known[name] = tuple(
            int(value) if value.is_Integer else value
            for value in coord
        )

aliases = {
    name: group
    for group in form_groups.values()
    if len(group) > 1
    for name in group
}

print(len(known.keys()))
print(known["SHOVEL"])
print(known["X"])
print(sorted(aliases["X"]))