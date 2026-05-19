import random
import time

responses = [
    "It is certain.",
    "It is decidedly so.",
    "Without a doubt.",
    "Yes - definitely.",
    "You may rely on it.",
    "As I see it, yes.",
    "Most likely.",
    "Outlook good.",
    "Yes.",
    "Signs point to yes.",
    "Reply hazy, try again.",
    "Ask again later.",
    "Better not tell you now.",
    "Cannot predict now.",
    "Concentrate and ask again.",
    "Don't count on it.",
    "My reply is no.",
    "My sources say no.",
    "Outlook not so good.",
    "Very doubtful."
]

def magic_8_ball():
    print("Welcome to the Digital Magic 8-Ball!")
    while True:
        question = input("\nAsk a yes/no question (or type 'quit' to exit): ")
        if question.lower() == 'quit':
            break
        if not question.strip():
            print("You must ask a question!")
            continue
            
        print("Thinking...")
        time.sleep(1)
        print(f"Magic 8-Ball says: {random.choice(responses)}")

if __name__ == "__main__":
    magic_8_ball()
