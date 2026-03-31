days = int(input("Enter the number of days the car will be rented for:"))
cost = int(input("what is the current cost per day in dollars?:"))
weekend = input("does the rental period include a weekend day (yes/no):")
## calculate base cost
base_cost = days * cost
# check if rentals include a weekend if yes apply a 10% discount
if weekend == "yes":
    total_cost = base_cost * .9
    print(f"The total cost of the car rental for{days}days at ${cost} per  day and with a 10% weekend discount comes to{total_cost}")
else:
    print(f"The total cost of the car rental for {days} days at ${cost} per day comesout to{base_cost}")
    
