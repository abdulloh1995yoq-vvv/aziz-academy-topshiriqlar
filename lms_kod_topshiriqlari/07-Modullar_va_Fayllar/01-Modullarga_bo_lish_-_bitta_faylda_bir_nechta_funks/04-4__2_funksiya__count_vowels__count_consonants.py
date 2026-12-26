def count_vowels(s): return sum(c.lower() in "aeiou" for c in s)
def count_consonants(s): return sum(c.isalpha() and c.lower() not in "aeiou" for c in s)
s = input()
print(count_vowels(s), count_consonants(s), sep="\n")