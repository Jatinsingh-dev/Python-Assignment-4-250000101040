def digit_sum(n):
    return sum(int(d) for d in str(abs(n)))

print("Sum of digits:", digit_sum(1234))