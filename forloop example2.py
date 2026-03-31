shoe_sizes = [30,34,35,36,37,38,39,40,41,42,43,44,45,46]

user_size = int(input("Enter your shoe size: "))

for shoe in shoe_sizes:
    if shoe == user_size:
        print(f"The {shoe} size is available ✅")
        break
else:

    print(f"Sorry, size {user_size} is not available ❌")
     
