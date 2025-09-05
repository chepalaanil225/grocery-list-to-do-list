grocery_list = [] 

while True:
    #show menu 
    print("\n-- Grocery/ To-Do List ---") 
    print("1. Add item") 
    #for to do - add task,view list,remove tasks,exit.
    
    print("2. View list") 
    print("3. Remove item") 
    print("4. Exit") 

    #Get user choice 
    choice = input("Enter your choice(1-4): ")

    if choice == '1':
        #Add item 
        item = input("Enter item to add: ")
        grocery_list.append(item) 
        print(f" '{item}' added to your list.") 

    elif choice == '2':
        #View list 
        if grocery_list:
            print(" Your list:", grocery_list)
        else:
            print("Your list is empty.") 

    elif choice == '3':
        #Remove item 
        if grocery_list:
         item = input("Enter item to remove: ")
         if item in grocery_list:
             grocery_list.remove(item) 
             print(f" '{item}' removed from your list.")
         else:
             print(f" '{item}' not found in your list.")
        else:
            print("Your list is empty, nothing to remove.")

    elif choice == "4":
        #Exit 
        print(" Exiting... Goodbye!") 
        break 
    else:
        print("Invalid choice, please try again.")    
             

