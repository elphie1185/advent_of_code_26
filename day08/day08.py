import math


# code
def get_n_character(n: int, seed: str) -> str:
    return seed[n-1:(n-1+n)]

def get_extended_seed(extended_seed: str, minimum_seed_length: int) -> str:
    i = 0
    while len(extended_seed) < minimum_seed_length:
        character_to_append = get_n_character(i, extended_seed)
        reverse_character_to_append = character_to_append[::-1]
        extended_seed += reverse_character_to_append
        i+=1
    
    return extended_seed

with open("day08/input.txt", "r") as file:
    file_content = list(file.read().splitlines())

password_instructions = dict(
    line.split(": ")
    for line in file_content
)

password_start = int(password_instructions["Password start"])
password_length = int(password_instructions["Password length"])

# Part 1
minimum_seed_length = password_start + password_length
seed_start = password_instructions["Seed"]

extended_seed = get_extended_seed(seed_start, minimum_seed_length)

password_end = password_start-1 + password_length
print(extended_seed[password_start-1:password_end])

# Part 2
def get_iteration_for_extended_seed_character_index(
	extended_seed_index: int, 
    initial_seed_length: int,
) -> int:
    generated_char_index = extended_seed_index - initial_seed_length
    # total generated characters = (n*(n+1)/2)
    completed_iterations = (math.isqrt(8 * generated_char_index +1) - 1) // 2
    return completed_iterations+1

def get_generated_chars_before_iteration(iteration: int) -> int:
    return (iteration * (iteration - 1)) // 2

def get_character_at_extended_seed_index(
    extended_seed_index: int,
    initial_seed: str,
) -> str:
    initial_seed_length = len(initial_seed)

    # Keep jumping backward until the index lands inside the original seed
    while extended_seed_index >= initial_seed_length:
        # Get the iteration that created the current extended_seed_index
        iteration = get_iteration_for_extended_seed_character_index(
            extended_seed_index, 
            initial_seed_length
        )
        # get the start index of the chunk produced by the iteration
        chunk_start_index = (
            initial_seed_length + get_generated_chars_before_iteration(iteration)
        )
        # get the index of the character within the chunk
        index_within_chunk = extended_seed_index - chunk_start_index
        source_start_index = iteration - 1
        # Undo the chunk reversal to find the offset in the earlier slice
        unreversed_offset = (iteration - 1) - index_within_chunk
        extended_seed_index = source_start_index + unreversed_offset

    return initial_seed[extended_seed_index] 


part2_start = password_start + 100000000000000

password_chars = []
for i in range(password_length):
    current_index = (part2_start - 1) + i
    char = get_character_at_extended_seed_index(current_index, seed_start)
    password_chars.append(char)

print("".join(password_chars))
