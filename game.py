"""Main game logic and flow"""

from ui import (
    print_header,
    show_rules,
    show_player_stats,
    show_problem,
    get_timed_answer,
    show_turn_header,
    show_victory,
    show_defeat,
    print_separator,
    pause,
    get_input
)
from problem import generate_problem, check_answer
from combat import (
    handle_timeout,
    handle_correct_answer,
    handle_wrong_answer,
    handle_attack,
    handle_heal
)

class GameAction:
    """Enum-like class for game actions"""
    ANSWER = "answer"
    ATTACK = "attack"
    HEAL = "heal"
    GIVE_UP = "give up"

def process_turn(current_player, opponent, round_num):
    """
    Process a single player's turn.
    Returns True if game should continue, False if game over.
    """
    show_turn_header(current_player)
    
    # Show stats
    show_player_stats(current_player)
    show_player_stats(opponent)
    
    # Generate and show problem
    problem, correct_answer = generate_problem(round_num)
    show_problem(problem)
    
    # Get player input
    user_input, elapsed = get_timed_answer()
    
    # Process input
    if user_input is None:
        # Timeout
        result = handle_timeout(current_player)
        print(result["message"])
    
    elif user_input.lower() == GameAction.GIVE_UP:
        # Surrender
        print(f"\n🏳️  {current_player.name} surrendered!")
        show_victory(opponent)
        return False
    
    elif user_input.lower() == GameAction.ATTACK:
        # Attack opponent
        result = handle_attack(current_player, opponent)
        print(result["message"])
    
    elif user_input.lower() == GameAction.HEAL:
        # Heal self
        result = handle_heal(current_player)
        print(result["message"])
    
    else:
        # Check if answer is correct
        is_correct, user_answer = check_answer(user_input, correct_answer)
        
        if is_correct:
            result = handle_correct_answer(current_player, correct_answer)
            print(result["message"])
        else:
            result = handle_wrong_answer(current_player, user_answer, correct_answer)
            print(result["message"])
    
    # Check for game over
    if not current_player.is_alive():
        show_defeat(current_player)
        show_victory(opponent)
        return False
    
    if not opponent.is_alive():
        show_defeat(opponent)
        show_victory(current_player)
        return False
    
    pause(2)
    return True

def play_game(player1, player2):
    """Main game loop"""
    round_num = 1
    
    while player1.is_alive() and player2.is_alive():
        print_header(f"ROUND {round_num}")
        
        # Player 1's turn
        if not process_turn(player1, player2, round_num):
            return
        
        # Player 2's turn
        if not process_turn(player2, player1, round_num):
            return
        
        round_num += 1
        print("\n" + "⏬"*30)
        pause(1)
