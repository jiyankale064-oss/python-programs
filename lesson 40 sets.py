numbers = {10, 20, 30, 40, 50}

print(numbers)

#Add element

fruits = {"apple", "banana", "mango"}

fruits. add("orange")

print(fruits)

#Add multiple elements

numbers = {1, 2, 3}

numbers.update([4, 5, 6])

print(numbers)

#remove element

colors = {"red", "blue", "green"}

colors.remove("blue")

print(colors)

#Find the Union of Two Set

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

result = A.union(B)

print(result)

#Find the Intersection

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print(A.intersection(B))

#Find the Difference

A = {1, 2, 3, 4, 5}
B = {3, 4, 5}

print(A.difference(B))

#symmetric difference

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A.symmetric_difference(B))

#Remove duplicate
numbers = [10, 20, 10, 30, 20,40]

unique_numbers = set(numbers)

print(unique_numbers)

#Count Unique Words in a Sentence

sentence = "python is easy and python is powerful"

words = sentence.split()

unique_words = set(words)

print("Unique words:", unique_words)
print("Number of unique words:", len(unique_words))

#Find Common Students in Two Classes

class_A = {"Amit", "Riya", "Neha", "Rahul"}
class_B = {"Riya", "Rahul", "Sneha", "Karan"}

common_students = class_A & class_B

print("Common students:", common_students)

#Check Whether a Set Is a Subset


A = {1, 2}
B = {1, 2, 3, 4, 5}

print(A.issubset(B))

#Check Whether Two Sets Are Disjoint

A = {1, 2, 3}
B = {4, 5, 6}

print(A.isdisjoint(B))