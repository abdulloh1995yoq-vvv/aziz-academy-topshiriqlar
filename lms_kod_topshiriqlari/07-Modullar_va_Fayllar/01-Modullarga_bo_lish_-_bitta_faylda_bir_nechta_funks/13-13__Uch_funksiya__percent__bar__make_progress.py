d,t = map(int, input().split())
p = d * 100 // t
print(f"{p}% {'%' * (p // 10):.<10}")