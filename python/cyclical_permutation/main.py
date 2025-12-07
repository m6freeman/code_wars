
p = (
        (1, 2, 3, 4, 5, 6),
        (4, 3, 6, 2, 1, 5)
    )

p = (
        (2, 8),
        (8, 2)
    )



def is_cyclical(sequence_tuple):
    my_set = set(sequence_tuple[0])

    if not my_set:
        return True
    my_set.pop(sequence_tuple[1][0])
    is_cyclical(sequence_tuple[sequence_tuple[1]])
    return False

# print(is_cyclical(p))

q = zip(p[0], p[1])
for x in q:
    print(x)