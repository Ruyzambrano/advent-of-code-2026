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
from math import sqrt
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

def get_distance_from_point(origin: list[int], destination: list[int]) -> int:
    """uses pythagoras to calculate disctance"""
    return sqrt((destination[0] - origin[0])^2 + (destination[1] - origin[1]^2))

def get_all_distances_from_point(point: list[int], data: list[list[int]]) -> list[int]:
    return [get_all_distances_from_point(point, destination) for destination in data]

def find_rotated_squares(grid: list[str]):
    """Squares share the same length sides. 
    Each hash will be equidistant from each other using the pythagoric a2 + b^2 = c^2
    find all hashes as coordinates as [i, j], then the distances between the two [i2-i1, j2-j1]
    solve for c: sqrt((i2-i1)^2 + (j2-j1)^2)"""
    trees = {
        (r, c)
        for r, row in enumerate(grid)
        for c, val in enumerate(row)
        if val == '#'
    }
    
    count = 0
    # Iterate through all ordered pairs of distinct trees
    for r1, c1 in trees:
        for r2, c2 in trees:
            if (r1, c1) == (r2, c2):
                continue
            
            dr = r2 - r1
            dc = c2 - c1
            
            # Rotate vector 90 degrees to find the other two corners
            p3 = (r1 - dc, c1 + dr)
            p4 = (r2 - dc, c2 + dr)
            
            if p3 in trees and p4 in trees:
                count += 1
                
    # Each square is found once per edge (4 times total)
    return count // 4


if __name__ == "__main__":
    data = read_input("input.txt")
    print(find_rotated_squares(data))