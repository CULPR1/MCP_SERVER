import math


def permutation(n: int, r: int) -> int:
    if r < 0 or r > n:
        return 0
    return math.perm(n, r)


def combination(n: int, r: int) -> int:
    # exact integer result (the old loop used '/' and returned a float)
    if r < 0 or r > n:
        return 0
    return math.comb(n, r)
