#  Palindrome Checker
#  A palindrome is a word, phrase, number, or other sequence of characters which reads the same backward as forward, such as "madam" or "racecar"

"""word = input("Enter a word for palindrome check: ")
rev_word = word[::-1]
if word == rev_word:
    print(f"{word} is a palindrome.")
else:
    print(f"{word} is not a palindrome.")"""


# count the number of vowels in a string

word = input("Enter a word to count vowels: ")
vowels = "aeiouAEIOU"
count = 0
for char in word:
    if char in vowels:
        count += 1
print(f"The number of vowels in '{word}' is: {count}")

"""
word = "Gunjan"
vowels = "aeiouAEIOU"
count = 0
for char in word:
    if char in vowels:
        count += 1
print(f"The number of Vowels in '{word}' is : {count}")
"""

# Word Counter
"""word = input("Enter a sentence to count words: ")
words = word.split()
print(f"The number of words in the sentence is: {len(words)}")


a = input("Enter a sentence to count words: ")
b = a.split()
print("The number of words in the sentence is: ", len(b))"""