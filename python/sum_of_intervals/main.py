def sum_of_intervals(intervals: list[list[int]]) -> int:
    my_set: set = set()
    for each_pair in intervals:
        for i in range(each_pair[0], each_pair[1]):
            my_set.add(i)
    return len(my_set)


test = [[1, 4], [7, 10], [3, 5]]


print(sum_of_intervals(test))

