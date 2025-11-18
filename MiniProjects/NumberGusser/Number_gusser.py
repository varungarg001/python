import random

# random.randrange(start,end)  end is not included
# random.randrange(end)    (0,end)

# print(random.randrange(-1,11))
# print(random.randint(-1,11))   # end is also included

def validate_input(top_of_range):
    if(top_of_range.isdigit()):
        top_of_range=int(top_of_range)
    
        if(top_of_range<=0):
            print("Please enter a number larger than 0 next time ")
            quit()
        return top_of_range
        
    else:
        print("please provide a number next time")
        quit()
        

def validate_user_guess(user_guess):
    
    if(user_guess.isdigit()):
        return int(user_guess)
    else:
        print("Please enter a number next time ")
        quit()
            



top_of_range=validate_input(input("Type a number: "))


random_number=random.randint(0,top_of_range)
total_guess=0

while True:
    user_guess=validate_user_guess(input("Make a Guess: "))
    total_guess+=1
    
    if(user_guess == random_number):
        print("You got right! ")
        print(f'You took {total_guess} guess to get it correct')
        break
    else:
        print("Take another guess! ")
        if user_guess>random_number:
            print("Your number is greater than the number you have to guess")
        else:
            print("Your number is lesser than the number you have to guess")
    
