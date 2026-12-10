Q1: A teacher records five marks: 78, 85, 62, 90, 71. Create the list. Print the whole list, the first mark, the last mark and
how many marks there are
marks = [78, 85, 62, 90, 71]
print("Whole list:", marks)
print("First mark:", marks[0])
print("Last mark:", marks[-1])
print("Number of marks:", len(marks))

Q2: A shop has the fruits apple, banana, mango and grapes. Print them as a numbered list starting from 1.
fruits = ["apple", "banana", "mango", "grapes"]
for i in range(len(fruits)):
    print(i + 1, fruits[i])
  
Q3: Ask the user how many marks they want to enter, read that many marks, store them in a list and print the list.
  n = int(input("How many marks do you want to enter? "))
marks = []
for i in range(n):
    mark = int(input("Enter mark: "))
    marks.append(mark)
print("Marks list:", marks)

Q4: The third mark in [78, 85, 62, 90, 71] was typed wrongly. Change it to 95. Then add a late student's mark, 88, at the end.
marks = [78, 85, 62, 90, 71]
marks[2] = 95
marks.append(88)
print("Updated marks:", marks)


