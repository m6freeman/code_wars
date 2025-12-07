from functools import cache, lru_cache


@lru_cache(maxsize=4)
def four_square_decomposition(n):
    if n == 0:
        return (0, 0, 0, 0)

    max_square_root = int(n**0.5) + 1
    squares = [i * i for i in range(max_square_root)]

    for a in range(max_square_root):
        for b in range(a, max_square_root):
            for c in range(b, max_square_root):
                for d in range(c, max_square_root):
                    if squares[a] + squares[b] + squares[c] + squares[d] == n:
                        return (a, b, c, d)

    return None


n = 2**1024
result = four_square_decomposition(n)
print(f"The four squares for {n} are: {result}")
