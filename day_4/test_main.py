import pytest

from main import count_instructions, score_all_instructions


@pytest.mark.parametrize("barcode, instruction_count", 
                         [
                            ("rgbrgbrgbr", 3),
                            ("?zr", 2),
                            ("o??v???y", 5), 
                            ("??bg?v??", 4), 
                            ("??b?????", 1), 
                            ("???", 1)
                          ])
def test_count_instructions(barcode, instruction_count):
    assert count_instructions(barcode) == instruction_count
    
def test_score_all_instructions():
    assert score_all_instructions(["rgbrgbrgbr",
                                   "?vr",
                                "o??v???y",
                                "??bg?v??",
                                "??b?????",
                                "???"]) == 16