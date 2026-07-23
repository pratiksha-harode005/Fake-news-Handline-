#1=import the random module
import random

#2=create a subject
subjects=[
    "Shahrukh Khan",
    "Virat Kohli",
    "Nirmala Sitharaman",
    "A Mumbai Cat",
    "A group of Monky"
]

actions=[
    "launches",
    "cencels",
    "dances with",
    "eat",
    "declares war on"
]

places_or_things=[
    'at Red Fort',
    'in mumbai local train',
    'a plat of samosa',
    'insite parliament',
    'at Ganga ghat'
]

#3 start the headline generation loop
while True:
    subject=random.choice(subjects)
    action=random.choice(actions)
    places_or_thing=random.choice(places_or_things)
    
    headline=f"Braking News: {subject} {action} {places_or_thing}"
    print("\n"+headline)
    
    user_input=input("\n Do you want another handlines...? (yes/no) ").strip()
    if user_input == "no":
        break
    
#print Good by message
print('\n thank You for using Fake News Handline Generator.Have a Fun day')