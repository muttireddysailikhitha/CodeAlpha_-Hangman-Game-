"""
Hangman Game
A simple text-based Hangman game where the player guesses a word one letter at a time.
"""

import random


def display_hangman(attempts_left):
    """Display the hangman figure based on attempts left."""
    stages = [
        """
           ------
           |    |
           |    O
           |   \\|/
           |    |
           |   / \\
           -
        """,
        """
           ------
           |    |
           |    O
           |   \\|/
           |    |
           |   / 
           -
        """,
        """
           ------
           |    |
           |    O
           |   \\|/
           |    |
           |   
           -
        """,
        """
           ------
           |    |
           |    O
           |   \\|
           |    |
           |   
           -
        """,
        """
           ------
           |    |
           |    O
           |    |
           |    |
           |   
           -
        """,
        """
           ------
           |    |
           |    O
           |   
           |    
           |   
           -
        """,
        """
           ------
           |    |
           |    
           |   
           |    
           |   
           -
        """
    ]
    print(stages[attempts_left])


def display_word(word, guessed_letters):
    """Display the word with revealed letters and underscores for hidden letters."""
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()


def play_game():
    """Main game function."""
    # Predefined list of 5 words
    words = ["python", "hangman", "programming", "developer", "computer"]
    
    # Select a random word
    word = random.choice(words)
    
    # Game variables
    guessed_letters = []
    attempts_left = 6
    game_over = False
    
    print("=" * 50)
    print("       WELCOME TO HANGMAN!")
    print("=" * 50)
    print(f"\nThe word has {len(word)} letters.")
    print("You have 6 incorrect guesses allowed.")
    print("-" * 50)
    
    # Main game loop
    while attempts_left > 0 and not game_over:
        # Display current state
        display_hangman(attempts_left)
        print("\nWord: " + display_word(word, guessed_letters))
        print(f"\nAttempts left: {attempts_left}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        print("-" * 50)
        
        # Get player guess
        guess = input("Enter a letter: ").lower().strip()
        
        # Validate input
        if len(guess) != 1:
            print("\n⚠ Please enter exactly one letter!")
            continue
        
        if not guess.isalpha():
            print("\n⚠ Please enter a letter (a-z)!")
            continue
        
        if guess in guessed_letters:
            print(f"\n⚠ You already guessed '{guess}'!")
            continue
        
        # Add guess to guessed letters
        guessed_letters.append(guess)
        
        # Check if guess is in the word
        if guess in word:
            print(f"\n✓ Good job! '{guess}' is in the word!")
            
            # Check if player won
            word_revealed = True
            for letter in word:
                if letter not in guessed_letters:
                    word_revealed = False
                    break
            
            if word_revealed:
                game_over = True
                print("\n" + "=" * 50)
                print("       CONGRATULATIONS! YOU WON!")
                print("=" * 50)
                print(f"\nThe word was: {word}")
                print(f"You guessed it with {attempts_left} attempts remaining!")
        else:
            attempts_left -= 1
            print(f"\n✗ Sorry! '{guess}' is NOT in the word!")
            
            if attempts_left == 0:
                display_hangman(attempts_left)
                print("\n" + "=" * 50)
                print("         GAME OVER! YOU LOST!")
                print("=" * 50)
                print(f"\nThe word was: {word}")
                print("Better luck next time!")
        
        print()
    
    # Ask to play again
    print("\n" + "=" * 50)
    play_again = input("Do you want to play again? (yes/no): ").lower().strip()
    if play_again == "yes" or play_again == "y":
        print()
        play_game()
    else:
        print("\nThanks for playing! Goodbye!")


# Run the game
if __name__ == "__main__":
    play_game()

