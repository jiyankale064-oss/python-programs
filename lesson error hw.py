try:

    a = int(input("Enter First Number"))
    b = int(input("Enter Second  Number"))

    result = a / b
    print("Result", result)

except ZeroDivisionError:
    print("cannot be divided by zero error")    

##########################################################################################


try:

   z = int(input("ENTER AN INTEGER: "))
   print("your integer is :", z )

except ValueError:
  print("Please enter a valid integer!")

############################################################################

try:
    s = input("Enter a number: ")
    z = int(s)
    print("Converted integer:", z)
except ValueError:
    print("Cannot convert text to integer!")  

####################################################################################3


try:
    n = int(input("Enter a number: "))
    result = 100 / n
    print("Result:", result)
except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError:
    print("Please enter a number!")

#################################################################################

try:
    n = int(input("Enter a number: "))
    print("You entered:", n)
except ValueError:
    print("Error! You entered a text not a number.") 

############################################################################


my_list = [10, 20, 30,40,50,60,70]

try:
    print(my_list[4])
except IndexError:
    print("Error! 5th element does not exist.")