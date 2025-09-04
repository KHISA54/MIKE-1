
import random
import time

class NumberGuessingGame:
    def __init__(self):
        self.secret_number = 0
        self.attempts = 0
        self.max_attempts = 7
        self.game_over = False
        self.won = False
        
    def start_new_game(self, min_num=1, max_num=100):
        """Start a new game with a random number"""
        self.secret_number = random.randint(min_num, max_num)
        self.attempts = 0
        self.game_over = False
        self.won = False
        self.min_num = min_num
        self.max_num = max_num
        
    def make_guess(self, guess):
        """Make a guess and return feedback"""
        self.attempts += 1
        
        if guess == self.secret_number:
            self.won = True
            self.game_over = True
            return "🎉 Congratulations! You guessed it!"
        elif guess < self.secret_number:
            hint = "📈 Too low! Try a higher number."
        else:
            hint = "📉 Too high! Try a lower number."
            
        if self.attempts >= self.max_attempts:
            self.game_over = True
            return f"💀 Game Over! The number was {self.secret_number}"
            
        return hint
    
    def get_status(self):
        """Get current game status"""
        remaining = self.max_attempts - self.attempts
        return f"""
🎯 NUMBER GUESSING GAME
=======================
Range: {self.min_num} - {self.max_num}
Attempts used: {self.attempts}/{self.max_attempts}
Attempts remaining: {remaining}
"""

def play_number_game():
    """Main game loop for number guessing"""
    game = NumberGuessingGame()
    
    print("🎮 WELCOME TO NUMBER GUESSING GAME! 🎮")
    print("=" * 45)
    print("Instructions:")
    print("- I'm thinking of a number between 1 and 100")
    print("- You have 7 attempts to guess it")
    print("- I'll give you hints after each guess")
    print("- Type 'quit' to exit")
    print("=" * 45)
    
    while True:
        game.start_new_game()
        print(f"\n🎯 NEW GAME STARTED!")
        print(game.get_status())
        print("I'm thinking of a number... Make your guess!")
        
        while not game.game_over:
            try:
                user_input = input(f"\nEnter your guess (1-100): ").strip()
                
                if user_input.lower() == 'quit':
                    print("Thanks for playing! 👋")
                    return
                
                guess = int(user_input)
                
                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue
                
                result = game.make_guess(guess)
                print(f"\n📧 RESULT: {result}")
                
                if not game.game_over:
                    print(game.get_status())
                    
            except ValueError:
                print("Please enter a valid number.")
        
        play_again = input("\nWould you like to play again? (yes/no): ").strip().lower()
        if play_again not in ['yes', 'y']:
            print("Thanks for playing! Goodbye! 👋")
            break

if __name__ == "__main__":
    play_number_game()
