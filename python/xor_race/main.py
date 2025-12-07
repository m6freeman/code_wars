from functools import reduce
import operator
import timeit
import matplotlib.pyplot as plt
from matplotlib import rcParams

# Set the font to xkcd if available
rcParams["font.family"] = "xkcd Script"


def fun_a(seq: list[int]) -> int:
    return reduce(operator.xor, seq)


def fun_b(seq: list[int]) -> int:
    return next(iter([x for x in seq if seq.count(x) % 2 == 1]))


# Prepare data for plotting
test: list[int] = [1, 2, 2, 3, 3, 3, 4, 3, 3, 3, 2, 2, 1]
# Linear increase in n
n_values: list[list[int]] = [test * 1, test * 11, test * 111]
# Linear increase in repetitions
repetitions = [100, 1000, 10000]

# Store results for varying n
results_a = []
results_b = []

# Measure execution time for varying n
for seq in n_values:
    time_a = timeit.timeit(lambda: fun_a(seq), number=1000)
    time_b = timeit.timeit(lambda: fun_b(seq), number=1000)
    results_a.append(time_a)
    results_b.append(time_b)

# Check lengths and contents before plotting
print("n_values:", [len(seq) for seq in n_values])
print("results_a:", results_a)
print("results_b:", results_b)

# Plotting the results for varying n
with plt.xkcd():
    plt.figure(figsize=(12, 6))
    plt.plot([len(seq) for seq in n_values], results_a, label="Function A", marker="o")
    plt.plot([len(seq) for seq in n_values], results_b, label="Function B", marker="o")
    plt.title("Execution Time vs. Size of Input List")
    plt.xlabel("Size of Input List (n)")
    plt.ylabel("Execution Time (seconds)")
    plt.xscale("log")  # Use logarithmic scale for better visualization
    plt.legend()
    plt.grid()
    # plt.show()

# Store results for varying repetitions
results_a_reps = []
results_b_reps = []

# Measure execution time for varying repetitions
for rep in repetitions:
    time_a = timeit.timeit(lambda: fun_a(test * 9), number=rep)
    time_b = timeit.timeit(lambda: fun_b(test * 9), number=rep)
    results_a_reps.append(time_a)
    results_b_reps.append(time_b)

# Check lengths and contents before plotting
print("repetitions:", repetitions)
print("results_a_reps:", results_a_reps)
print("results_b_reps:", results_b_reps)

# Plotting the results for varying repetitions
with plt.xkcd():
    plt.figure(figsize=(12, 6))
    plt.plot(repetitions, results_a_reps, label="Function A", marker="o")
    plt.plot(repetitions, results_b_reps, label="Function B", marker="o")
    plt.title("Execution Time vs. Number of Repetitions")
    plt.xlabel("Number of Repetitions")
    plt.ylabel("Execution Time (seconds)")
    plt.xscale("log")  # Use logarithmic scale for better visualization
    plt.legend()
    plt.grid()
    plt.show()
