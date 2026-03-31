folded_shirts = 0
no_of_shirts_to_fold = 5
while folded_shirts < no_of_shirts_to_fold:
    folded_shirts += 1
    print(f"you have folded {folded_shirts} shirt(s)")
print("All shirts are folded")
folded_shirts = 0
folded_socks = 0
folded_pants = 0
while True:
    cloth_type = input("Enter clothing type (shirts/socks/pants) or 'done' to stop: ").lower()
    
    if cloth_type == "done":
        break
    elif cloth_type == "shirts":
        folded_shirts += 1
        print(f"You have folded {folded_shirts} shirt(s)")
    elif cloth_type == "socks":
        folded_socks += 1
        print(f"You have folded {folded_socks} sock(s)")
    elif cloth_type == "pants":
        folded_pants += 1
        print(f"You have folded {folded_pants} pant(s)")
    else:
        print("Unknown clothing type!")

print(f"\nFinal Count:")
print(f"Shirts folded: {folded_shirts}")
print(f"Socks folded: {folded_socks}")
print(f"Pants folded: {folded_pants}")