"""User interface and display functions"""

import time
from config import HEALTH_BAR_SCALE, MAX_ARMOR_DISPLAY, TIMEOUT_SECONDS

def print_header(text, width=60):
    """Print a centered header"""
    print("\n" + "="*width)
    print(text.center(width))
    print("="*width)

def print_separator(width=60, char="="):
    """Print a separator line"""
    print(char*width)

def get_input(prompt):
    """Get input from user"""
    return input(prompt).strip()

def show_rules():
    """Display game rules"""
    print_header("GAME RULES")
    print(f"⏰ Solve math problems within {TIMEOUT_SECONDS} seconds")
    print("✅ Correct answer: +1 Armor")
    print("❌ Wrong/timeout: -2 Damage (armor absorbs first)")
    print("⚔️  Type 'attack' → Spend 3 armor, deal 5 damage")
    print("💚 Type 'heal' → Spend 2 armor, restore 3 health")
    print("🏳️  Type 'give up' → Surrender")
    print("🏆 First to 0 health loses!")
    print_separator()

def show_player_stats(player):
    """Display player statistics"""
    hp = player.health
    armor = player.armor
    
    # Health bar
    filled = "█" * (hp // HEALTH_BAR_SCALE)
    empty = "░" * ((100 - hp) // HEALTH_BAR_SCALE)
    
    # Armor display
    armor_display = "🛡️ " * min(armor, MAX_ARMOR_DISPLAY)
    if armor > MAX_ARMOR_DISPLAY:
        armor_display += f"(+{armor - MAX_ARMOR_DISPLAY})"
    
    print(f"\n{player.name}:")
    print(f"  ❤️  HP: [{filled}{empty}] {hp}/100")
    print(f"  🛡️  Armor: {armor_display if armor > 0 else 'None'}")

def show_problem(problem):
    """Display the math problem"""
    print(f"\n📝 Solve this: {problem}")
    print(f"💡 Or type: 'attack' | 'heal' | 'give up'")

def get_timed_answer(timeout=TIMEOUT_SECONDS):
    """
    Get answer with time tracking.
    Returns tuple of (answer, elapsed_time)
    """
    print(f"\n⏰ You have {timeout} seconds! Type your answer and press Enter:")
    
    start_time = time.time()
    answer = input("> ").strip()
    elapsed = time.time() - start_time
    
    if elapsed > timeout:
        print(f"⏰ Too slow! ({elapsed:.1f} seconds)")
        return None, elapsed
    else:
        print(f"✓ Answered in {elapsed:.1f} seconds")
        return answer, elapsed

def show_turn_header(player):
    """Display turn header for current player"""
    print(f"\n{'='*60}")
    print(f">>> {player.name.upper()}'S TURN <<<".center(60))
    print(f"{'='*60}")

def show_victory(winner):
    """Display victory message"""
    print(f"\n🏆 {winner.name.upper()} WINS THE GAME! 🏆")

def show_defeat(loser):
    """Display defeat message"""
    print(f"\n💀 {loser.name} has been defeated!")

def pause(seconds=2):
    """Pause for given seconds"""
    time.sleep(seconds)
