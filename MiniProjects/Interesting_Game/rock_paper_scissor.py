import random


user_score=0
computer_score=0
options=['rock','scissors','paper']

while True:
    user_input=input("Type Rock/Paper/Scissors or Q to quit: ").lower()
    
    if user_input=='q':
        break
        
    if user_input not in options:
        print("Enter the valid value")
        continue
    
    random_number=random.randint(0,2)
    
    # rock:0, paper:2, scissors:1
    
    computer_pick=options[random_number]
    print("computer picked", computer_pick + ".")
    
    if user_input==computer_pick:
        print("Nobody won, this round")
        continue
    
    elif user_input == 'rock' and computer_pick == 'scissors':
        print("You won, this round")
        user_score+=1
        
    elif user_input == 'paper' and computer_pick == 'rock':
        print("You won, this round")
        user_score+=1
        
    elif user_input == 'scissors' and computer_pick ==  'paper':
        print("You won, this round")
        user_score+=1
        
    else:
        print("Computer won, this round")
        computer_score+=1
        
    
print("You won", user_score, "times.")
print("Computer won", computer_score, "times.")
print("GoodBye!")
    
        