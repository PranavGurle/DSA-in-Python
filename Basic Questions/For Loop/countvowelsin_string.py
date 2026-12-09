string = "education"

vowels="aeiou"

count = 0;
for char in string:
    if char in vowels:
        count += 1

print(f"the total vowels in {string} is {count}")