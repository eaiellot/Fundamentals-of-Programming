#Ethan Aiello
#10/11/2024

def display_menu():
    print("The Wizard Inventory Program 6-2  -  Ethan Aiello")
    print("COMMAND MENU")
    print("show - Show all items")
    print("grab  - Grab an item")
    print("edit - Edit an item")
    print("drop  - Drop an item")
    print("exit - Exit program")
    print()

def list(item_list):
    for i, item in enumerate(item_list, start=1):
        print(f"{i}. {item}")
    print()
def add(item_list):
    item = input("Name: ")
    item_list.append(item)
    print(f"{item} was added.\n")
    
def delete(item_list):
    number = int(input("Number: "))
    if number < 1 or number > len(item_list): 
        print("Invalid item number.\n")
    else:
        item = item_list.pop(number-1)
        print(f"{item} was dropped.\n")
    
def edit(item_list): #function for editing
    number = int(input("Number: "))
    if number < 1 or number > len(item_list): 
        print("Invalid item number.\n")
    else:
        new_name = input("Updated name: ") #ask for new name
        item_list.pop(number-1) #remove old entry
        item_list.insert(number-1, new_name) #put in new name
        print("Item number", number, "was updated.\n")
        
def main():
    item_list = ["wizard cloak","wand of power","ring of strength"]

    display_menu()
    while True:
        command = input("Command: ")
        if command.lower() == "show": 
            list(item_list)   
        elif command.lower() == "grab":
            if len(item_list) < 4: #checks to see how many items you are holding
                add(item_list)
            else:
                print("You can's hold anymore items. Drop something first.")
                print()
        elif command.lower() == "edit":
            edit(item_list) #calls edit function
        elif command.lower() == "drop":
            delete(item_list)  
        elif command.lower() == "exit":
            break
        else:
            print("Not a valid command. ",
                  "Please try again.\n")

    print("Bye!")

if __name__ == "__main__":
    main()
