import pytest

from main import score_steps, rainbow_walk, rearrange_instructions


@pytest.mark.parametrize("instr, score", [("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)])
def test_score_steps(instr, score):
    assert rainbow_walk(instr) == score

def test_rearrange_instructions():
    assert rearrange_instructions("vrvbvg") == "rvvvbg"


@pytest.mark.parametrize("input_instruction, score", [("vrvbvgh", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103)])
def test_rearrange_for_best_score(input_instruction, score):
    assert rainbow_walk(rearrange_instructions(input_instruction)) == score
