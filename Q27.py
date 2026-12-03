def greatest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    return c

print("Greatest:", greatest(12, 45, 30))