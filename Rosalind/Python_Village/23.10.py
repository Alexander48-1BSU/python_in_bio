# Rosalind INI2: Variables and Some Arithmetic (solved)
# with open("rosalind_ini2.txt") as f:
#     dataset= f.read()
#
# a,b = map(int, dataset.split())
#
# print(f**2b**2)

# Rosalind INI3: Strings and Lists (solved)
# with open("rosalind_ini3.txt") as f:
#     s = f.readline().strip()                  # line 1: the string
#     a, b, c, d = map(int, f.readline().split())  # line 2: four numbers
# print(f'{s[(a):(b+1)]}',f'{s[(c):(d+1)]}')

# Rosalind INI4: Conditions and Loops (solved)
# with open("rosalind_ini4.txt") as f:
#     a, b = map(int, f.read().split())
#
# total = 0
#
# for i in range(a, b+1):
#     if not i%2==0:
#         total+=i
#
# print(total)

# Rosalind INI5: Working with Files (solved)
# with open("rosalind_ini5.txt") as f:
#     lines = f.readlines()  # list of all lines, each still ending in "\n"
#
# with open("t5_output.txt", "w") as w:
#     for i in lines[1::2]:
#         w.write(i)

# Rosalind INI6: Dictionaries
#
# Given: A string s of length at most 10000 letters.
#
# Return: The number of occurrences of each word in s, where words are
# separated by spaces. Words are case-sensitive, and the lines in the
# output can be in any order.
#
# Sample Dataset:
#   We tried list and we tried dicts also we tried Zen
#
# Sample Output (any order):
#   and 1
#   We 1
#   tried 3
#   dicts 1
#   list 1
#   we 2
#   also 1
#   Zen 1

# --- Solution 1: set + .count() (works; switched off with #) ---
# with open("rosalind_ini6.txt") as f:       # open the dataset for reading
#     words=f.read().split()                 # whole text -> list of words (split() cuts at spaces/line breaks)
#
# for i in set(words):                       # set(words): every different word once; i = the current word
#  print(i, (words.count(i)))                # print the word and how often it appears in the full list (.count)
#                                            # works; reads the whole list once per different word

# --- Solution 2: dictionary (write below) ---

d = {}
# test lines, switched off so 'x' doesn't end up in the answer:
# d.update({'x':1 })
# print((d.get('x')))
# print(list(d.keys()))
# print(list(d.items()))
# print(list(d.values()))


with open("rosalind_ini6.txt") as f:
    w=f.read().split()


# --- Ideal solution (reference, switched off with #; select the lines and press Ctrl+/ to run it) ---
# with open("rosalind_ini6.txt") as f:
#     words = f.read().split()                      # text -> list of words
#
# counts = {}                                       # word -> how many times it appears
# for word in words:
#     counts[word] = counts.get(word, 0) + 1        # current count (0 for a new word) + 1
#
# for word, n in counts.items():                    # one line per different word
#     print(word, n)                                # "word count", the format Rosalind wants
#
# # Shortest version (same output), for later:
# # from collections import Counter
# # for word, n in Counter(words).items():
# #     print(word, n)


with open("rosalind_ini6.txt") as f:
    words = f.read().split()     

d ={}
for i in words:
    d[i]=d.get(i,0)+1


for superkey, supervalue in d.items():
    print(superkey, supervalue)