def split_words(s): return s.split()
def longest_word(words): return max(words, key=len)
print(longest_word(split_words(input())))