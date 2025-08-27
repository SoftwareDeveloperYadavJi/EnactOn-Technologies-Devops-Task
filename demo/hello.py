import random
import time
import string

# Random greeting generator
def random_greeting():
    greetings = ["Yo!", "Sup, homie?", "Greetings, earthling!", "Wassup wassup!", "Aloha, chaos style!"]
    return random.choice(greetings)

# Generate a random "secret" code
def secret_code():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))

# Silly ASCII art
def print_ascii_monster():
    print("""
    ~:---:~
   / | | | \
  /_________\\
   |  ***  | 
   |  ***  | 
   |_______|
   """)

# Random number spiral
def number_spiral(n):
    return [random.randint(1, 100) for _ in range(n)]

# Funky string reverser with a twist
def funky_reverse(text):
    return ''.join(c + random.choice(['!', '?', '*']) for c in text[::-1])

# Main chaotic function
def random_fuccny_stucf():
    print(random_greeting())
    time.sleep(1)
    
    # Random number spiral
    print("Generating chaotic number spiral...")
    spiral = number_spiral(10)
    for i, num in enumerate(spiral):
        print(f"Chaos #{i+1}: {num * '*'} ({num})")
    
    # Secret code drop
    print("\nDropping a secret code...")
    time.sleep(0.5)
    print(f"Code: {secret_code()}")
    
    # ASCII monster attack
    print("\nOH NO! A wild ASCII monster appears!")
    print_ascii_monster()
    time.sleep(1)
    
    # Random string nonsense
    words = ["banana", "zombie", "ninja", "pickle", "galaxy"]
    chosen_word = random.choice(words)
    print(f"\nFunky word of the day: {chosen_word}")
    print(f"Reversed with chaos: {funky_reverse(chosen_word)}")
    
    # Random math shenanigans
    print("\nDoing some totally useless math...")
    a = random.randint(1, 50)
    b = random.randint(1, 50)
    print(f"{a} + {b} = {a + b}, but who cares?")
    print(f"{a} x {b} = {a * b}, because why not?")
    
    # Countdown to chaos
    print("\nChaos countdown initiated...")
    for i in range(5, 0, -1):
        print(f"{i}...")
        time.sleep(0.3)
    print("BOOM! Absolute randomness achieved!")
    
    # Random fortune
    fortunes = [
        "You will find a shiny penny in a parallel universe.",
        "A wild llama will guide you to wisdom.",
        "Your next sandwich will be legendary.",
        "Beware of rogue squirrels stealing your vibes.",
        "The stars say: Yawn less, chaos more."
    ]
    print(f"\nYour fortune: {random.choice(fortunes)}")
    
    # Final random pattern
    print("\nDrawing a chaotic star pattern...")
    for i in range(5):
        print(' ' * (4 - i) + '*' * (2 * i + 1))
    for i in range(4, -1, -1):
        print(' ' * (4 - i) + '*' * (2 * i + 1))

# Run the madness
if __name__ == "__main__":
    print("Initiating random fuccny stucf protocol...")
    random_fuccny_stucf()
    print("\nChaos complete. Go do something weird.")