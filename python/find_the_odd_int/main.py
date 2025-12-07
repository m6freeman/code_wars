# Given an array of integers, find the one that appears an odd number of times.

# There will always be only one integer that appears an odd number of times.

from functools import reduce
import operator


def find_it(seq: list[int]) -> int:
    return reduce(operator.xor, seq)


assert find_it([7]) == 7
assert find_it([0]) == 0
assert find_it([1, 1, 2]) == 2
assert find_it([0, 1, 0, 1, 0]) == 0
assert find_it([1, 2, 2, 3, 3, 3, 4, 3, 3, 3, 2, 2, 1]) == 4
