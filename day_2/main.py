"""
Looking for the index of the last instruction
distance between letters
roygbv
r -> o = 1
r -> y = 2
etc

start = 0


option 1: construct a string of roygbv's and treewalk
option 2: r * number of r's + map above
{
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}


r-> o = 1
o-> y = 2


"""


def read_input(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()

def score_steps(instructions: str) -> int:
    highest_count = 0
    scoring_matrix = {
                        "r": 6,
                        "o": 1,
                        "y": 2,
                        "g": 3,
                        "b": 4,
                        "v": 5
                    }
    for letter in "roygbv":
        number_letters = instructions[:-1].count(letter)
        if number_letters > highest_count:
            print(letter, number_letters)
            highest_count = number_letters
    return highest_count*6 + scoring_matrix.get(instructions[-1])

def rainbow_walk(instructions: str) -> int:
    score = 0
    if not isinstance(instructions, list):
        instructions = list(instructions)
    current_letter = "r"
    scoring_matrix = {
                        "r": 0,
                        "o": 1,
                        "y": 2,
                        "g": 3,
                        "b": 4,
                        "v": 5
                    }
    while len(instructions) > 0:
        next_letter = instructions.pop(0)
        distance = scoring_matrix.get(next_letter) - scoring_matrix.get(current_letter)
        if distance <= 0:
            distance += 6
        score += distance
        print(current_letter, next_letter, score)
        current_letter = next_letter
    return score

def rearrange_instructions(instructions: str) -> list[str]:
    furthest_letter = {
        "r": "rvbgyo",
        "o": "orvbgy",
        "y": "yorvbg",
        "g": "gyorvb",
        "b": "bgyorv",
        "v": "vbgyor"
    }
    
    instruction_list = list(instructions)
    current_letter = "r"
    new_order = []
    while len(instruction_list) > 0:
        priority_order = furthest_letter.get(current_letter)
        for letter in priority_order:
                try:
                    index_item = instruction_list.index(letter)
                    current_letter = instruction_list.pop(index_item)
                    new_order.append(current_letter)
                    break
                except:
                    pass
    return "".join(new_order)
        

if __name__ == "__main__":
    data = read_input("input.txt")
    print(rainbow_walk(rearrange_instructions(data)))