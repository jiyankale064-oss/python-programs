i = 1
while i <= 50:
    print(i)
    i = i + 1
#################################3
    i = 5
while i <= 100:
    print(i)
    i = i + 5
####################################3


i = 2
total = 0
while i <= 50:
    total = total + i
    i = i + 2
print(total)
######################################################



n = int(input("Enter number: "))
i = 1
while i <= 10:
    print(n, "x", i, "=", n * i)
    i += 1
#############################################



n = int(input("Enter number: "))
fact = 1
i = 1
while i <= n:
    fact = fact*i
    i = 1 + i
print(fact)
#################################################


n = int(input("Enter number: "))
count = 0
while n > 0:
    count += 1
    n //= 10
print(count)
#########################################



n = int(input("Enter number: "))
total = 0
while n > 0:
    total += n % 10
    n //= 10
print(total)

########################################3



n = int(input("Enter number: "))
rev = 0
while n > 0:
    rev = rev * 10 + n % 10
    n //= 10
print(rev)

############################################



n = int(input("Enter number: "))
temp = n
rev = 0
while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10
###############################################



if n == rev:
    print("Palindrome")
else:
    print("Not Palindrome")