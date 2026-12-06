marks = [88, 72, 95, 61, 79]

#Right to left


for mark in reversed(marks):
    print(mark)

for mark in marks[::-1]:
    print(mark)

for i in range(len(marks) -1, -1, -1):
    print(marks[i])






#Left to right
"""
for mark in marks:
    print(mark)

for i in range(len(marks)):
    print(marks[i])"""
