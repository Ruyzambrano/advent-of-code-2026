from pytest import fixture, mark

from main import find_squares, find_rotated_squares


@fixture
def square_one():
    return [
        "#...#",
        ".....",
        ".....",
        ".....",
        "#...#",
    ]


@fixture
def square_one_medium():
    return [
        ".#..#",
        ".....",
        ".....",
        ".#..#",
        ".....",
    ]


@fixture
def square_one_small():
    return [
        ".....",
        ".....",
        ".##..",
        ".##..",
        ".....",
    ]


@fixture
def busy_square_one():
    return [
        "#.###",
        ".##.#",
        "##.##",
        ".#.#.",
        ".##.#",
    ]


@fixture
def two_symmetrical():
    return [
        "#..#",
        ".##.",
        ".##.",
        "#..#",
    ]


@fixture
def two_corner():
    return [
        "#...#",
        ".....",
        "..#.#",
        ".....",
        "#.#.#",
    ]


@fixture
def two_even():
    return [
        "#...#..",
        ".......",
        "..#...#",
        ".......",
        "#...#..",
        ".......",
        "..#...#",
    ]


@fixture
def five_even():
    return [
        "#.#.#",
        ".....",
        "#.#.#",
        ".....",
        "#.#.#",
    ]


@fixture
def two_small():
    return [
        ".##..",
        ".##.#",
        ".....",
        "#.##.",
        "..##.",
    ]


@fixture
def full_thirty():
    return [
        "#####",
        "#####",
        "#####",
        "#####",
        "#####",
    ]


@fixture
def diagonal_square():
    return [
        ".#...", 
        "....#", 
        ".....", 
        "#....", 
        "...#."
    ]


@fixture
def diamond_square():
    return [
        "..#..", 
        ".....", 
        "#...#", 
        ".....", 
        "..#.."
    ]


@fixture
def bigger_diamond():
    return [
        "....#..", 
        ".......", 
        "#......", 
        ".......", 
        "......#", 
        ".......", 
        "..#...."]


@fixture
def six_diagonals():
    return [
        "..#....", 
        "....#..", 
        ".#....#", 
        "...#...", 
        "#....#.", 
        "..#....", 
        "....#.."]


@fixture
def five_dense():
    return [
        "#.###", 
        ".##.#", 
        "##.##", 
        ".#.#.", 
        ".##.#"]


@mark.parametrize(
    "board_name, score",
    [
        ("square_one", 1),
        ("square_one_medium", 1),
        ("square_one_small", 1),
        ("busy_square_one", 1),
        ("two_symmetrical", 2),
        ("two_corner", 2),
        ("two_even", 2),
        ("five_even", 5),
        ("two_small", 2),
        ("full_thirty", 30),
    ],
)
def test_find_squares(board_name, score, request):
    board = request.getfixturevalue(board_name)
    assert find_squares(board) == score


@mark.parametrize(
    "board_name, score",
    [
        ("diagonal_square", 1),
        ("diamond_square", 1)
    ]
)
def test_find_rotated_squares(board_name, score, request):
    board = request.getfixturevalue(board_name)
    assert find_rotated_squares(board) == score