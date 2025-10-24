#Ethan Aiello
#11/19/2024
#I got it to work and was too afraid to touch anything else
#so formatting is a bit weird

print("Pig Latin Translator - Ethan Aiello")
print()

def main():
    choice = "y"
    while choice == "y":
        
        english = get_english() #get text
        print()
    
        print(f"English: {english}") #show english text

        english_split = split(english)
        pig_latin = get_latin(english_split)

        print(f"Pig Latin: {pig_latin}")
        print()
        choice = input("Continue? (y/n): ")    
        print()
        
    print("Bye!")

def get_english():
    english = input("Enter text: ").strip().lower() #removes extra spaces and makes all lowercaese
    english = english.replace(".", "") #removes punctuation
    english = english.replace("?", "")
    english = english.replace("!", "")
    english = english.replace(",", "")
    return english

def split(english): #split text at spaces
    english_split = english.split(" ")
    return english_split

def get_latin(english):
    pig_latin = ""
    for word in english:
        vowels = [ "a", "e", "i", "o", "u" ] #vowel array
        if word[0:1] in vowels: #checks if the first letter is a vowel
            pig_latin += word + "way "
        else:
            counter = 0
            for letter in list(word): #finds the vowel so it can split properly
                if letter in vowels:
                    break
                else:
                    if letter == "y": #checks for y
                        break
                    else:
                        counter += 1
            pig_latin += word[counter:] + word[:counter] + "ay "
    return pig_latin



if __name__ == "__main__":
    main()
