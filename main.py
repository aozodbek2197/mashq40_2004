# 1-mashq
def longest_palindrome(s):
    if not s: return ""
    longest = ""
    for i in range(len(s)):
        for j in range(i+1, len(s)+1):
            substr = s[i:j]
            if substr == substr[::-1] and len(substr) > len(longest):
                longest = substr
    return longest

print(longest_palindrome("babad"))  
# 2-mashq
def reverse_words(sentence):
    return ' '.join(sentence.split()[::-1])

print(reverse_words("Python dasturlash tili juda kuchli"))  
# 3-mashq
import sys
sys.setrecursionlimit(2000)

def fact(n):
    return 1 if n <= 1 else n * fact(n-1)

print(fact(100))
