# marks.py
def total(m):
    return sum(m)

def percentage(m):
    return total(m) / len(m)   # each subject out of 100

def grade(p):
    if p >= 75:
        return "A"
    elif p >= 60:
        return "B"
    elif p >= 40:
        return "C"
    return "Fail"