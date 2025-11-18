print("Welcome to my computer quiz! ")

playing=input("If you want to play type Yes otherwise No: ")

if (playing.strip().lower()) != 'yes':
    quit()
    
print("Okay! Let's Play")
score=0

answer=input("What does CPU stands for: ").strip()

if answer.lower() == "central processing unit":
    print("Correct! ")
    score+=1
else:
    print("Incorrect! ")
    

answer=input("What does GPU stands for: ").strip()

if answer.lower() == "graphical processing unit":
    print("Correct! ")
    score+=1
else:
    print("Incorrect! ")
    
answer=input("what does RAM stands for: ").strip()

if answer.lower() == "random access memory":
    print("Correct! ")
    score+=1
else:
    print("Incorrect! ")



answer=input("what does ROM stands for: ").strip()

if answer.lower() == "read only memory":
    print("Correct! ")
    score+=1
else:
    print("Incorrect! ")
    
    
answer=input("What does PSU stands for: ").strip()

if answer.lower() == "power supply unit":
    print("Correct! ")
    score+=1
else:
    print("Incorrect! ")
    

print("You got "+ str(score) + " question correct " + "out of 5")
print("You got "+ str((score/5)*100)+".")
    
    

