from itertools import permutations

def next_smaller(input_number):
    return next((x for x in sorted(list(map(int, map("".join, permutations(str(input_number))))), reverse=True) if x < input_number), -1)

def next_smaller1(input_number):
    input_number = list(str(input_number))
    return_number = input_number.copy()
    return_number[input_number.index(max(input_number))] = input_number[input_number.index(max(input_number)) + 1]
    return_number[input_number.index(max(input_number)) + 1] = input_number[input_number.index(max(input_number))]
    return int("".join(return_number))


x = 11911
print(next_smaller1(x))

