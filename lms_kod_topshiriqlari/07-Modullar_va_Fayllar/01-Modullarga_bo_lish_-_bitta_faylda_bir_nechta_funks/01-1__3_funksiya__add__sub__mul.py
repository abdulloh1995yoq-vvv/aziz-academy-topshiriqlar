def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b

def main():
    a, b = map(int, input().split())
    print(add(a,b), sub(a,b), mul(a,b), sep="\n")
    
main()