from p1 import NumFinder


def test_find_smallest_and_largest():
    finder = NumFinder()

    result = finder.find([5, 2, 10, 3])

    assert result == (2, 10)

    