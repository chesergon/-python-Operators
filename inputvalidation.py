#input validation is the process of checking data entered matches the requirements of the program
# its an ideal way to respond  to improper inputs
## EXAMPLE
#age = int(input("Enter your age:"))
#print("In five years ,you will be",age + 10)
# input validation using if

age = int(input("Enter your age:"))
if age< 18:
    print("age cannot e less than 18")
elif age >120:
    print("Age cannot be greater than 120")
else :
    print(" your age is",age)
 # another method
def getValid():
    while True :
        age = int(input("Enter your age:"))
        if age.isdigit():
            if age< 18:
                print("age cannot e less than 18")  
            elif age >120:
                print("Age cannot be greater than 120")
            else :
                print(" your age is",age)
                break
        else:
            print("Enter a numerical value")    
getValid()


## core validation techiques
# type checking:checks the tupes of variables that we have
# checking for an integer
value = int(input ("Enter a value:"))
#isinstance() = checks the type of variable
if isinstance(value,int):
    print("an integer")
else:
    print("not an integer")   
print("Your value is:",value) 


# using range checking ,check that the score is within a range (0-100)
score = float(input("Enter a score:"))
if isinstance(score ,(int,float)):
    if int(score) in range(0,100):# range cannot take decimal point soyou just convert the score if decimal to an integer it works correctly so decimals are also valid if enterd
        print("score is valid")
    else:
        print("score is out of range")
else:
    print("not a number")

if not isinstance(value,int(range(0,100))):
    if value < 0:
        print("You entered a negative integer")
    elif value > 100:
        print("You entered a value greater than 100")  
    else:
        print("not an integer")  

## i