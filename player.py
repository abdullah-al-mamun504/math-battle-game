"""Player management and statistics"""

from config import STARTING_HEALTH, STARTING_ARMOR

class Player:
    """Represents a player in the game"""
    
    def __init__(self, name):
        self.name = name
        self.health = STARTING_HEALTH
        self.armor = STARTING_ARMOR
    
    def is_alive(self):
        """Check if player is still alive"""
        return self.health > 0
    
    def add_armor(self, amount):
        """Add armor to player"""
        self.armor += amount
    
    def heal(self, amount):
        """Heal player, capped at max health"""
        old_health = self.health
        self.health = min(STARTING_HEALTH, self.health + amount)
        return self.health - old_health  # Return actual amount healed
    
    def has_armor(self, amount):
        """Check if player has enough armor"""
        return self.armor >= amount
    
    def spend_armor(self, amount):
        """Spend armor (returns True if successful)"""
        if self.armor >= amount:
            self.armor -= amount
            return True
        return False
    
    def get_stats(self):
        """Return player statistics as dictionary"""
        return {
            "name": self.name,
            "health": self.health,
            "armor": self.armor
        }

def create_players():
    """Create two players from user input"""
    from ui import print_header, get_input
    
    print_header("PLAYER SETUP")
    name1 = get_input("Enter Player 1 name: ")
    name2 = get_input("Enter Player 2 name: ")
    
    player1 = Player(name1)
    player2 = Player(name2)
    
    print(f"\n🎮 {name1} vs {name2}")
    
    return player1, player2
