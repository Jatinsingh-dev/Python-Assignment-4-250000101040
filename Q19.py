def is_palindrome(s):
    s = s.lower()
    return s == s[::-1]

print("Palindrome" if is_palindrome("Madam") else "Not palindrome")