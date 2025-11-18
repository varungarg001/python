HISTORY_FILE='./history.txt'

def show_history():
    with open(HISTORY_FILE,"r") as file:
        lines= file.readlines()
        if(len(lines)==0):
            print("No History Found")
        else:
            for line in lines:
                print(line.strip())
                
                

def clear_history():
    with open(HISTORY_FILE,'w') as file:
        print("History Cleared")
        
    

def save_history(equation,result):
    with open(HISTORY_FILE,'a') as file:
        file.write(equation + " = " + str(result)+"\n")
        
        
def calculate(user_input):
    list_of_input=user_input.split(" ")
    
    if(len(list_of_input)!=3):
        print("Invalid Input")
        return
    
    symbol=list_of_input[1]
    
    if(symbol=='+'):
        result=int(list_of_input[0])+int(list_of_input[2])
    elif(symbol=='-'):
        result=int(list_of_input[0])-int(list_of_input[2])
    elif(symbol=='*'):
        result=int(list_of_input[0])*int(list_of_input[2])
    elif(symbol=='/'):
        if (int(list_of_input[2])==0):
            print("Cannot divide by zero")
            return
        result=int(list_of_input[0])/int(list_of_input[2])
    else:
        return "Wrong input"
    
    save_history(user_input,result)
    return result

def main():
    print("---------------SIMPLE CALCULATOR----------------")
    
    while True:
        user_input=input("Enter the equation or command (history, clear history, exit) ").strip()
        
        if user_input.lower()=='exit':
            print("GoodBye, See You Soon")
            break
        elif user_input.lower()=='history':
            show_history()
        elif user_input.lower()=='clear history':
            clear_history()
        else:
            print(calculate(user_input))
            
            
            
main()
            
    