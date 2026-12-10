

word = input("Enter a word brother: ")

vowels = 'aeiou'

count = 0
index = 0

while index < len(word):
    if word[index].lower() not in vowels and word[index].isalpha():
        count +=1
    index += 1

print("number of consonents", count)
    
