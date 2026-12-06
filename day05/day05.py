import re

from collections.abc import Callable
from itertools import combinations_with_replacement

def A(input: str, A: str) -> str:
    if input == '0':
        return A
    return input+A

def multiply(input: str, A: str) -> str:
    output = int(input) * int(A)
    return str(output)

def divide(input: str, A: str) -> str:
    output = int(input) // int(A)
    return str(output)

def replace(input: str, A: str, B: str) -> str:
    return input.replace(A, B)

def octal(input:str) -> str:
    output = oct(int(input))
    return str(output)

def shorten(input: str): 
    if len(input)==1: 
        return str(0)

    return input[:-1]


def get_int_input(all_inputs: list) -> list:
    return [input for input in all_inputs if re.fullmatch(r"\[\d+\]", input)]

def get_all_combo_of_n(all_inputs: list, n_input: int) -> list[list]:
    integer_inputs = get_int_input(all_inputs)

    return [
        combo for combo in combinations_with_replacement(all_inputs, n_input)
        if combo and combo[0] in integer_inputs
    ]


def get_match(operation: str) -> str:
    for k, v in patterns.items():
        if re.fullmatch(v, operation):
            return k

def get_operation(operation: str) -> Callable:
    match = get_match(operation)
    return operations[match]

# def calculate_combination_total(combinations: list) -> int:
#     input_value = 0
#     for combination in combinations: 
#         match = get_match(combination)
#         print(combination, match)
#     return

patterns = {
    "[A]": re.compile(r"\[\d+\]"),
    "[*A]": re.compile(r"\[\*\d+\]"),
    "[/A]": re.compile(r"\[/\d+\]"),
    "[A->B]": re.compile(r"\[\d+->\d+\]"),
    "[oct]": re.compile(r"\[oct\]"),
    "[bksp]": re.compile(r"\[bksp\]"),
}

operations = {
    "[A]": lambda a: a,
    "[*A]": multiply,
    "[/A]": divide,
    "[A->B]": replace,
    "[oct]": octal, 
    "[bksp]": shorten,
}

with open("day05/input.txt", "r") as file:
    f = file.read()

possible_options = f.split()
potential_combinations = get_all_combo_of_n(possible_options, 3)
combination_total = 0

test_combo = potential_combinations[1]

for item in test_combo: 
    operation = get_operation(item)
    combination += operation()

# combination_totals = [
#     calculate_combination_total(combination)
#     for combination in potential_combinations
# ]
# print(combination_totals)