

def permutation(n: int, r: int) -> int:
    value = 1
    i = 0
    while i < r:
        value = value * (n - i)
        i += 1

    return value

def combination(n: int,r: int) -> int:
    value = 1
    i = 0
    while i < r:
        value = value * (n - i) /(i + 1)
        i += 1
    return value