def yigindi(n): return 0 if n <= 0 else n + yigindi(n - 1)
print(yigindi(int(input())))