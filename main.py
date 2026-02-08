"""Math Battle Game - Main Entry Point"""

from ui import print_header, show_rules, get_input
from player import create_players
from game import play_game

def main():
    """Main function to run the game"""
    print_header("MATH BATTLE GAME")
    
    # Create players
    player1, player2 = create_players()
    
    # Show rules
    show_rules()
    get_input("\nPress Enter when ready to start...")
    
    # Start game
    play_game(player1, player2)
    
    # Ask to play again
    print("\n" + "="*60)
    play_again = get_input("Play again? (yes/no): ").lower()
    
    if play_again in ["yes", "y"]:
        main()
    else:
        print("\nThanks for playing! 👋")

if __name__ == "__main__":
    main()
