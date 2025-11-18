def readFile():
    func_task = {}
    file_obj = open("Task Mangement Data.txt","r")
    while True:
        line = file_obj.readline()
        if not line:
            break
        
        data = line.strip().split(",")
        func_task[data[0]] = data[1]
    
    file_obj.close()
    return func_task


def writeFile(tasks):
    count=0
    f1 = open("Task Mangement Data.txt","w")
    for key in tasks:
        count+=1
        f1.write(f"{count},{tasks[key]}")
        f1.write('\n')
    f1.close()
        


def task():
    tasks = {} 
    count=0
    
    tasks = readFile()
    
    print(f"Previous Task: {tasks}")
    
    
    writeFile(tasks)
    count = len(tasks)
    
    print("---- Welcome To the Task Management App ----")
    no_task = int(input("Enter the number of Task you want to add in the Application  "))
    

    for i in range(1,no_task+1):
        print(f"Enter the {i} task")
        task_name = input()
        count+=1
        tasks[count]=task_name
    writeFile(tasks)
    print(f"Today's tasks are\n{tasks}")
    print("------------------------------------------------------------------------")
    while True:
        operation = int(input("Enter 1 for add\nEnter 2 for update\nEnter 3 for Delete\nEnter 4 for view the task list\nEnter 5 Exit: "))

        if operation==1:
            add= input("Entet task you want to add: ")
            count+=1
            tasks[count] = add
            
            
            print(f"Tasks in op 1{tasks}")
            writeFile(tasks)
            
            print("Task Added Successfully")
            print("------------------------------------------------------------------------")
            
        elif operation==2:
            updated_val = (input("Enter the Value of that task you want to update "))
            if updated_val in tasks:
                add = input("Enter the updated value of task: ")
                tasks[updated_val] = add
                print(f"Task Updated Successfully")
                print(f"List of tasks are\n {tasks}")
                print("------------------------------------------------------------------------")
                writeFile(tasks)
                
                
            else:
                print("Invalid Value")
                print("------------------------------------------------------------------------")
        
        elif operation==3:
            deleted_val = (input(f"Enter the task number you want to delete: "))
            if deleted_val in tasks:
                tasks.pop(deleted_val)
                print("Tasks Deleted Successfully")
                print("------------------------------------------------------------------------")
                writeFile(tasks)
                tasks = readFile()
                print(f"Updated list:\n{tasks}")
                
            else:
                print("Invalid input")
                print("------------------------------------------------------------------------")
                
        elif operation==4:
            for i in tasks:
                print(f"{i}:{tasks[i]}")
            print("------------------------------------------------------------------------")
                
        elif operation==5:
            break


task()
    
        
    