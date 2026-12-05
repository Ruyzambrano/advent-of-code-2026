"""
Find all squares of #'s
for row:
find first # index
does index have a pair below
find second # index
go down to find #
go across to check if has #
if yes: +1
"""

import re


def read_input(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read().splitlines()

def find_squares(data: list[str]) -> int:
    square_count = 0
    for first_row_index, first_row in enumerate(data[:-1]):
        for first_column_index, first_corner in enumerate(first_row[:-1]):
            if first_corner == "#":
                horizontal_index = first_column_index + 1
                vertical_index = first_row_index + 1
                while horizontal_index < len(first_row) and vertical_index < len(data):
                    second_corner = first_row[horizontal_index]
                    if second_corner == "#":
                        third_corner = data[vertical_index][first_column_index]
                        if third_corner == "#":
                            fourth_corner = data[vertical_index][horizontal_index]
                            if second_corner == "#" and third_corner == "#" and fourth_corner == "#":
                                square_count += 1
                    horizontal_index += 1
                    vertical_index += 1
    return square_count

def find_rectangles(data: list[str]) -> int:
    rectangle_count = 0
    hash_list = []
    for row in data:
        hash_row = [match.start() for match in re.finditer(r"#", row)]
        if len(hash_row) > 1:
            hash_list.append(hash_row)
    for first_index, first_row in enumerate(hash_list[:-1]):
        for second_index, second_row in enumerate(hash_list[first_index+1:]):
            for first_corner_index, first_corner in enumerate(first_row[:-1]):
                for second_corner in first_row[first_corner_index+1:]:
                    for third_corner_index, third_corner in enumerate(second_row[:-1]):
                        for fourth_corner in second_row[third_corner_index+1:]:
                            print(first_corner, second_corner, third_corner, fourth_corner)
                            if first_corner == third_corner and second_corner == fourth_corner:
                                rectangle_count +=1 
    return rectangle_count

if __name__ == "__main__":
    data = read_input("input.txt")
    print(find_squares(data))