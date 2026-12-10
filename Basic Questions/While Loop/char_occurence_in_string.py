word = "success is a previlage that is not come successss"

char = "s"
count = 0
index = 0

while index < len(word):
    if word[index].lower() in char:
        count += 1

    index += 1

print(f"the occurrences of string in this strin s is {count}")