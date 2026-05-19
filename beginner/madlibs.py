def play_madlibs():
    print("Welcome to Mad Libs!")
    
    noun1 = input("Enter a noun: ")
    adjective1 = input("Enter an adjective: ")
    verb1 = input("Enter a verb (past tense): ")
    place = input("Enter a place: ")
    animal = input("Enter an animal: ")
    
    story = f"Once upon a time in {place}, there was a {adjective1} {noun1}. " \
            f"It loved to hang out with a giant {animal}. " \
            f"One day, they both {verb1} all the way to the moon!"
            
    print("\nHere is your story:\n")
    print(story)

if __name__ == "__main__":
    play_madlibs()
