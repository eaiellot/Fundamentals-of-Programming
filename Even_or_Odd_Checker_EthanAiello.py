#Ethan Aiello
#9/27/2024

print("Even or Odd Checker - Ethan Aiello")
print("")



def main(): #function
    
    get_thing() #runs function for checking if even or odd
    


def get_thing(): #function for checking if even or odd
    integer = (int(input("Enter an integer: ")))#gets input
    if integer % 2 == 0: #checks the remainder. i found this in a previous chapter
            print("You entered an EVEN number")
    else:
            print("You entered an ODD number")

if __name__ == "__main__":
    main()

