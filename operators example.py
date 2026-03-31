## prompting a user to choose a location
while True:

 location = input("choose a location you would wish to explore(forest/cave/beach)?") . lower() . strip()# allows a user input to not be case sensitive and space
if location == "forest" :
    print("you choose to take an adventure at the forest")
elif  location == "cave" :
    print("you choose to take an adventure to the cave")
elif location == "beach" :
    print("you choose to take an adventure to the beach")
else:
    print("Invalid location. Please choose forest, cave, or beach.") #this allows an  output incase a user does not enter forest,cave,beach
# automtically asks instead of stopping