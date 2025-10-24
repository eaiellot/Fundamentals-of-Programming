#Ethan Aiello
#11/1/2024

import random
import sys

def exit_program():
    print("Terminating program.")
    sys.exit()

def display_menu():
    print("The Wizard Inventory Program 8-2 Exceptions  -  Ethan Aiello")
    print("COMMAND MENU")
    print("walk  - Walk down the path")
    print("show - Show all items")
    print("drop  - Drop an item")
    print("exit - Exit program")
    print()

def show_items(items):
    items = read_items()
    for i, item in enumerate(items, start=1):
        print(f"{i}. {item}")
    print()
    
def delete(items):
    all_items = read_all()
    items = read_items()
    try:
        number = int(input("Number: "))
        if number < 1 or number > len(items): 
            print("Invalid item number.\n")
        else:
            item = items.pop(number-1)
            write_items(items) #updates inventory text file
            all_items.append(item)
            write_all(all_items) #updates forest items text file
            print(f"{item} was dropped.\n")
    except ValueError: #for if you dont enter a number
        print("Invalid item number. \n")

def write_items(items): #rewrites the text file, for if inventory items were added/dropped
    with open("wizard_inventory.txt", "w") as file:
        for item in items:
            file.write(f"{item}\n")

def read_items(): #reads the inventory items in the text file
    items = []
    try: 
        with open("wizard_inventory.txt") as file:
            for line in file:
                line = line.replace("\n", "")
                items.append(line)
        return items
    except FileNotFoundError:
        print("Inventory not found. Continuing with empty inventory")
        with open("wizard_inventory.txt", "w", newline="") as file: #makes the inventory text file if it isnt there
            print("")
        
            
def write_all(all_items): #rewrites the text file, for if forest items were added/dropped
    with open("wizard_all_items.txt", "w") as file:
        for item in all_items:
            file.write(f"{item}\n")

def read_all(): #reads the forest items in the text file
    all_items = []
    try:
        with open("wizard_all_items.txt") as file:
            for line in file:
                line = line.replace("\n", "")
                all_items.append(line)
        return all_items
    except FileNotFoundError: #ends the program if it cant find the all items file
        print("Could not find the items file.")
        exit_program()

def random_item(all_items):
    all_items = read_all()
    items = read_items()
    number = random.randint(1, len(all_items)-1) #get random number
    randomItem = all_items[number] #get random item
    print("while walking down the path, you see", randomItem)
    yesOrNo = input("do you want to grab it? (y/n) ") #user wants to grab item?
    if yesOrNo.lower() == "y": #user does want to grab item
        if len(items) < 4: #checks to see how many items you are holding
            print("you got", randomItem)
            print("")
            items.append(randomItem)
            write_items(items)
            all_items.pop(number)
            write_all(all_items)
        else:
             print("You can's hold anymore items. Drop something first.")
             print()
    elif yesOrNo.lower() == "n": #user does not want to grab item
                print("you leave", randomItem, "behind")

def main():
    all_items = read_all()
    items = read_items()
    display_menu()
    while True:
        command = input("Command: ")
        if command.lower() == "show": 
            show_items(items)   
        elif command.lower() == "walk":
            random_item(all_items)
        elif command.lower() == "drop":
            delete(items)  
        elif command.lower() == "exit":
            break
        else:
            print("Not a valid command. ",
                  "Please try again.\n")

    print("Bye!")

if __name__ == "__main__":
    main()
