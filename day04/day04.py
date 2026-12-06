import math

VALID_CHARS = {'r', 'g', 'b', 'o', 'v', 'y'}

def is_valid_repeat(barcode: str, subset_length: int) -> bool:
    for i in range(subset_length):
        cycle_chars = {barcode[j] for j in range(i, len(barcode), subset_length) if barcode[j] != '?'}
        
        if len(cycle_chars) > 1:
            return False
            
        if cycle_chars and not cycle_chars.issubset(VALID_CHARS):
            return False
            
    return True

def get_shortest_subset_length(barcode: str) -> int:
    barcode_length = get_barcode_length(barcode)
    for subset_length in range(1, barcode_length + 1):
        if is_valid_repeat(barcode, subset_length):
            return subset_length


def get_barcode_length(barcode: str) -> int:
    return len(barcode)


with open("day04/input.txt", "r") as file:
    barcodes = file.read().splitlines()

# many small barcodes
subset_lengths = [get_shortest_subset_length(barcode) for barcode in barcodes]
print(sum(subset_lengths))

# one big barcode
big_barcode = ''.join(barcodes)
big_subset_lengths = get_shortest_subset_length(big_barcode)
print(big_subset_lengths)