
def Task():
    tasks = []
    print("-------Welcome to Task Manager-------")
    total_task = int(input("How many task you want to add = "))   

    
    for i in range(1,total_task+1):
        task_name = input(f"enter task {i} = ")
        tasks.append(task_name)

    print(f"Today task \n {tasks}")

    while True:
        operation = int(input("Enter 1-Add\n2-Update\n3-Delete\n4-View\n5-Exit\n"))
        if operation == 1:
            add = input("Which task do you want to add = ")
            tasks.append(add)
            print(f"Task {add} is Sucessfully added...")

        elif operation == 2:
            update_val = input("Which task you want to update = ")
            if update_val in tasks:
                up = input("Enter the new task = ")
                ind = tasks.index(update_val)
                tasks[ind] = up
                print(f"Task {up} is Updated...")
        elif operation == 3:
                
                del_val = input("which do you want to delete = ")
                if del_val in tasks:
                  tasks.remove(del_val)
                print(f"Your task {del_val} has been deleted")
        
        elif operation == 4:
                print(f"Your tasks are {tasks}")
        elif operation == 5:
                     print("Exiting....")
                     break
        else:
             print("Invalid statment")

Task()
                     
                    
                
                    
                    
                    
                
                
    
            

           
                

                
                    
                    
                
                    
                    
                                    
            
            

        
                

       
                    
                
                    

       
        





