import re
from math import ceil

def read_input(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read().splitlines()
    
def read_input_oneline(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read().replace("\n", "")
    
    
def count_instructions(instruction: str) -> int:
    letter_choices = instruction.replace("?", "")
    minimum_instructions = len(letter_choices)
    if minimum_instructions <= 1:
        return 1
    instruction_size = 1
    while instruction_size < len(instruction):
        all_chars = []
        for i in range(instruction_size):
            chars = set()
            for j in range(i, len(instruction), instruction_size):
                if j < len(instruction) and instruction[j] != "?":
                    chars.add(instruction[j])
            if len(chars) > 0:
                all_chars.append(len(chars))
        if all([length == 1 for length in all_chars]):
            return instruction_size
        instruction_size += 1
    return instruction_size

def score_all_instructions(data: list[str]):
    return sum([count_instructions(instruction) for instruction in data])

if __name__ == "__main__":
    data = read_input("input.txt")
    print("Multiple Barcodes: ", score_all_instructions(data))
    data_oneline = read_input_oneline("input.txt")
    print("One Barcode: ", count_instructions(data_oneline))