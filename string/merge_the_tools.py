# HackerRank - https://www.hackerrank.com/challenges/merge-the-tools

def merge_the_tools(string, k):
    # divmod(a, b) returns a pair containing the quotient and remainder 
    # of a divided by b, equivalent to (a // b, a % b)
    q, r = divmod(len(string), k)
    substrings = []
    start = 0

    for i in range(q):
        size = k + (i < r)
        substrings.append(string[start:start + size])
        start += size

    for s in substrings:
        # remove duplicates from a list:
        # dict.fromkeys creates a dictionary using the keys you give it,
        # with the same value assigned to every key.
        # Its format is dict.fromkeys(keys, value) (the value is optional and defaults to None)
        print("".join(list(dict.fromkeys(s))))
  
if __name__ == '__main__':
    string, k = 'AABCAAADA', 3
    merge_the_tools(string, k)
