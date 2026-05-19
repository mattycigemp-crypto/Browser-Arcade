import random
import time

def print_slow(text):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(0.03)
    print()

def start_game():
    print_slow("You wake up in a dark, cold cave. You see two paths.")
    print_slow("1. Take the left path, which glows with a faint blue light.")
    print_slow("2. Take the right path, which smells like sulfur and smoke.")
    
    choice = input("Which path do you choose? (1/2): ")
    
    if choice == '1':
        blue_room()
    elif choice == '2':
        red_room()
    else:
        print_slow("Invalid choice. You sit there until you starve.")

def blue_room():
    print_slow("You enter a room filled with glowing blue crystals.")
    print_slow("A mysterious figure offers you a potion.")
    choice = input("Do you drink it? (y/n): ")
    if choice.lower() == 'y':
        print_slow("You drink the potion and gain magical powers! You easily escape the cave. YOU WIN!")
    else:
        print_slow("You refuse the potion. The figure gets angry and turns you into a frog. GAME OVER.")

def red_room():
    print_slow("You step into a scorching hot cavern. A dragon sleeps on a pile of gold.")
    choice = input("Do you try to sneak past (s) or fight the dragon (f)? (s/f): ")
    if choice.lower() == 's':
        if random.random() > 0.5:
            print_slow("You successfully sneak past the dragon and find the exit! YOU WIN!")
        else:
            print_slow("You step on a twig. The dragon wakes up and roasts you. GAME OVER.")
    else:
        print_slow("You charge at the dragon with your bare hands. It doesn't end well. GAME OVER.")

if __name__ == "__main__":
    start_game()
