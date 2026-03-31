savings_goal = 1000
current_savings = float(input("Enter your starting savings amount:$"))
while current_savings <savings_goal:
    print(f"keep saving! Youre ${savings_goal- current_savings:.2f}away from your goal.")
    additional_savings = float(input("Enter the amount youve saved since last check : $"))
    current_savings += additional_savings
print("congratulations youve reached your savings goal")
