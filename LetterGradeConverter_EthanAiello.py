#Ethan Aiello
#9/20/2024

print ("Letter Grade Converter - Ethan Aiello")

choice = "y"
while choice.lower() == "y": #starts loop
    print ("")
    numerical_grade = int(input("Enter numerical grade:  "))
    #checks input to see what letter grade you have
    if numerical_grade >= 88 and numerical_grade <= 100:
        print ("grade = A")
    elif numerical_grade >= 80 and numerical_grade <= 87:
        print ("grade = B")
    elif numerical_grade >= 67 and numerical_grade <= 79:
        print ("grade = C")
    elif numerical_grade >= 60 and numerical_grade <= 66:
        print ("grade = D")
    elif numerical_grade >= 0 and numerical_grade <= 60:
        print ("grade = F")
    else: #incase the number is not between 0 and 100
        print("Numerical grade must be between 0 and 100")
    print ("")
    choice = input("Continue? (y/n)")

print()
print("Bye!")
