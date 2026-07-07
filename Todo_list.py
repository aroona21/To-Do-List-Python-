#to do list (Project 2)

print("Welcome to the to do list")
print("Type 'view'to see tasks and 'quit' to exit")
print ("-"*10)

mytask=[]
while True: 
    
    user_input= input("Enter a task or view/quit: ")
   
    if user_input == 'quit':
    
        break
    
    elif user_input=="view":
    
        if len(mytask)== 0:
            print ("No tasks")

        else:  
            print ("-"*10)
            print( "Your tasks")
        
            for number, task in enumerate ( mytask,1):
                print (str(number)+"." + task)
            print ("-"*10)
    else:  
        mytask.append(user_input)
        print("Task added")
    
print ( "You have"+str(len(mytask))+" task(s) in your list") 
