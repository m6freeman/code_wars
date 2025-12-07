import numpy as np

def main1(args):
    differences = np.diff(args).tolist()
    diffs = list(zip(args, differences))
    differences.insert(0, 0)
    shifted_diffs = list(zip(args, differences))
    asdf = list(map(lambda x: x[0][0], filter(lambda x: x[0][1] != x[1][1], zip(diffs, shifted_diffs))))

    for v in vals_diffs:
        print(v)

    return ''.join(map(lambda x: f"{x[0]}," if (x[1] == 0) else f"{x[0]}-{x[0] + x[1]}," , vals_diffs))


def main(args):
    left_diff = np.diff(args).tolist()
    left_diff.append(0)

    reversed_args = args.copy()
    reversed_args.reverse()
    right_diff = np.diff(reversed_args).tolist()
    right_diff.reverse()
    right_diff.insert(0, 0)

    diff_pairs = dict(zip(args, zip(left_diff, right_diff)))

    print(list(diff_pairs.items())[0][1][0])
    for num in diff_pairs:
        if num[0][1][0] num[0][1][1]

    result = ''.join(filter(lambda x: x[1][0] + x[1][1] != 0, diff_pairs.items()))



    print(left_diff)
    print(args)
    print(right_diff)





if __name__ == "__main__":

    ###   '-6,-3-1,3-5,7-11,14,15,17-20'

    arg = [-6,-3,-2,-1,0,1,3,4,5,7,8,9,10,11,14,15,17,18,19,20]
    print(main(arg))
