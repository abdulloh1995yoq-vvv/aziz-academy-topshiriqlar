def clamp(x, lo, hi): return min(max(x, lo), hi)
def in_range(x, lo, hi): return lo <= x <= hi
def normalize(x, lo, hi): return (x - lo) / (hi - lo)
x, lo, hi = map(int,input().split())
print(clamp(x,lo,hi), in_range(x, lo, hi), f"{normalize(x, lo, hi):.2f}", sep="\n")