from collections import Counter
import math

with open("day01/input.txt", "r") as file:
    f = file.read().splitlines()

def get_items(item_list: list, n_items: int, most_common: bool = True) -> list:
    item_count = Counter(item_list)
    if most_common:
        items = item_count.most_common()[:n_items]
    else:
        items = item_count.most_common()[-n_items:]

    return [int(item[0]) for item in items]


#  Most common 3
most_common_item = get_items(f, 3)
items_product = math.prod(most_common_item)
print(items_product)

#  Least common 3
least_common_item = get_items(f, 3, False)
items_least = math.prod(least_common_item)
print(items_least)