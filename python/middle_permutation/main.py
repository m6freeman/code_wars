from itertools import permutations


def middle_permutation(input_string):
    permutation = [''.join(p) for p in permutations(input_string)]
    return permutation[(len(permutation)//2)-1:] \
        if len(permutation) % 2 == 0 else permutation[len(permutation)//2]


s = "abcdxg"

print(middle_permutation(s))
