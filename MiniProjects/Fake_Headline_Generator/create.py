# 1 import random module

import random 

# 2. create subjects

subjects=[
    "Shahrukh Khan",
    "Virat Kohli",
    "Nirmala Tai",
    "A Cat",
    "Monkeys",
    "Prime Minister Sahab",
    "Auto Rickshaw Driver"
]

# 3. actions

actions=[
    "launches a attack",
    "cancels",
    "dance with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
]

# 4. places or things

places_or_things=[
    "at red fort",
    "in mumbai local train",
    "inside parliament",
    "during ipl match",
    "near india gate",
    "riding a buffalo",
]

while True:
    subject=random.choice(subjects)
    action=random.choice(actions)
    places=random.choice(places_or_things)
    
    headline=f'BREAKING NEWS: {subject} {action} {places}'
    print('\n'+headline+'\n')
    
    answer=int(input("Press 1 For More Such headline or press anything for NO: ").strip())
    
    if(answer!=1):
        break
    

print("See You Soon, Have A Good Day")
    