# 1. Superset
A = {1, 2, 3, 4, 5}
B = {2, 3}
print("Is A superset of B?", A.issuperset(B))
print("Is B superset of A?", B.issuperset(A))

# 2. In A but not in B
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7}
print("In A but not in B:", A - B)

# Define cricket and football only once
cricket_players = {"Rahul", "Ram", "Josh", "Aarav", "Smith"}
football_players = {"Rohit", "Agastya", "Aarav", "Smith", "Raj"}

# 3. Both
print("Both:", cricket_players & football_players)

# 4. Either
print("Either:", cricket_players | football_players)

# 5. Remove duplicates
names = ["Rahul", "Ram", "Rahul", "Aarav", "Ram", "Smith"]
print("Without duplicates:", set(names))

# 6. Common numbers
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7}
print("Common:", A & B)

# 7. Fruits
fruits = {"apple", "banana", "mango", "orange", "grapes"}
print("Is apple there?", "apple" in fruits)

# 8. Length
numbers = {10, 20, 30, 40, 50}
print("Length:", len(numbers))