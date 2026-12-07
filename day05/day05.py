from collections.abc import Callable
import itertools
import re

def A(input: str, A: list) -> str:
    operation_input = A[0]
    if input == '0':
        return operation_input
    return input+operation_input

def multiply(input: str, A: list) -> str:
    output = int(input) * int(A[0])
    return str(output)

def divide(input: str, A: list) -> str:
    output = int(input) // int(A[0])
    return str(output)

def replace(input: str, A: list) -> str:
    return input.replace(A[0], A[1])

def octal(input:str, _: list) -> str:
    return oct(int(input))[2:]

def shorten(input: str, _: list) -> str:
    if len(input)==1:
        return str(0)

    return input[:-1]

def get_all_combo_of_n(all_inputs: list[str], n_input: int) -> list:
  return [
      combo
      for r in range(0, n_input + 1)
      for combo in itertools.product(all_inputs, repeat=r)
  ]

def get_match(operation: str) -> str | None:
    for k, v in patterns.items():
        if re.fullmatch(v, operation):
            return k

def get_operation(operation: str) -> Callable | None:
    match = get_match(operation)
    if match:
        return operations[match]

def get_operation_input(operation: str) -> list[str]:
    return re.findall(r'\d+', operation)

def calculate_combination_total(combination: list) -> str:
    input = '0'
    for item in combination:
        operation_input = get_operation_input(item)
        operation = get_operation(item)
        if operation:
            input = str(int(operation(input, operation_input)))

    return input

patterns = {
    "[A]": re.compile(r"\[\d+\]"),
    "[*A]": re.compile(r"\[\*\d+\]"),
    "[/A]": re.compile(r"\[/\d+\]"),
    "[A->B]": re.compile(r"\[\d+->\d+\]"),
    "[oct]": re.compile(r"\[oct\]"),
    "[bksp]": re.compile(r"\[bksp\]"),
}

operations = {
    "[A]": A,
    "[*A]": multiply,
    "[/A]": divide,
    "[A->B]": replace,
    "[oct]": octal,
    "[bksp]": shorten,
}

with open("day05/input.txt", "r") as file:
    f = file.read()

possible_options = f.split()

# Part 1
potential_combinations = get_all_combo_of_n(possible_options, 3)
all_totals = [
    calculate_combination_total(combination)
    for combination in potential_combinations
]
all_totals_without_duplicates = list(set(all_totals))
all_total_ints = [int(total) for total in all_totals_without_duplicates]
print(sum(all_total_ints))

# Part 2
buttons = [(get_operation(b), get_operation_input(b)) for b in possible_options]

seen = {'0'}
frontier = ['0']
while frontier:
    next_frontier = []
    for value in frontier:
        for operation, operation_input in buttons:
            if operation:
                new_value = str(int(operation(value, operation_input)))
            if len(new_value) <= 4 and new_value not in seen:
                seen.add(new_value)
                next_frontier.append(new_value)
    frontier = next_frontier

print(sum(int(v) for v in seen))
