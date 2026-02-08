"""Game configuration and constants"""

# Game settings
TIMEOUT_SECONDS = 15
STARTING_HEALTH = 100
STARTING_ARMOR = 0

# Damage and healing values
TIMEOUT_DAMAGE = 2
WRONG_ANSWER_DAMAGE = 2
ATTACK_DAMAGE = 5
HEAL_AMOUNT = 3

# Armor costs
ATTACK_ARMOR_COST = 3
HEAL_ARMOR_COST = 2
CORRECT_ANSWER_ARMOR_REWARD = 1

# Difficulty scaling
DIFFICULTY_ROUND_INTERVAL = 3  # Difficulty increases every N rounds
MAX_DIFFICULTY = 4
BASE_MAX_NUMBER = 10
DIFFICULTY_NUMBER_INCREMENT = 5

# Visual settings
HEALTH_BAR_SCALE = 5  # HP per bar segment
MAX_ARMOR_DISPLAY = 10  # Show icons up to this many
