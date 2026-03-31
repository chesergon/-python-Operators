star_milestones = [10,50,100],
achievement_messages =  [
    "Great start! You've earned 10 stars!",
    "Halfway there! 50 stars earned!",
    "Wow! You're a star master with 100 stars!"
]
for milestone in star_milestones:
    message_index = star_milestones.index(milestone)
    current_message = achievement_messages[message_index]
    print(current_message)
print(f"\nCongratulations! You've reached {len(star_milestones)} milestones in total!")    
