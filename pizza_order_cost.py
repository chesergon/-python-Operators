# Pizza Order Cost Calculator
# Calculates total cost based on size, toppings and delivery distance

# PSEUDOCODE
# 1. Get pizza size, toppings and delivery distance from user
# 2. Calculate base cost based on size
# 3. Calculate toppings cost
# 4. Calculate delivery fee
# 5. Display total cost
#inputs to prompt user to enter details of their pizza
pizza_size = input("Enter the size of your pizza(small/large):").lower()# ensures the users input is  not case sensitive even Large or Small could run
number_of_toppings = int(input("Enter the number of toppings added"))
delivery_distance = int(input("Enter the delivery distance"))
## calculating the basecost of the pizza
if pizza_size == "large":
  base_cost = 12
elif pizza_size == "small":
   base_cost = 8
else:   
    print("Invalid size. Please enter 'small' or 'large'.")  ## returns output icase user enters any other value apart from large or small
    base_cost = 0
print(f'The basecost of your pizza is ${base_cost}')
## calculating the cost of toppings
if 0<= number_of_toppings :
   toppings_cost = number_of_toppings * 1 #$1 for additional toppings
print(f'The cost of your toppings is ${toppings_cost}')   
## implementing the delivery fee calculation
## $2 for the first mile 
if  delivery_distance <=5 :
   delivery_cost = 2
else :
    delivery_cost = 2+(delivery_distance - 5)*1 # $1 for extra mile
print(f"The delivery fee is${delivery_cost}") 
## calculating the total cost   
total_cost =base_cost + toppings_cost + delivery_cost
print(f"Your total cost for the pizza order is ${total_cost}")
