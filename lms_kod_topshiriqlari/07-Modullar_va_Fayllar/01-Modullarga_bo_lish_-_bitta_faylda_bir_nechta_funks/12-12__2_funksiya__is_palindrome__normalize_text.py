s = [c.lower() for c in input() if c.isalpha()]
print(s == s[::-1])