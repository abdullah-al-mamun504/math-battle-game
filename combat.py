"""Combat mechanics and damage calculation"""

from config import (
    TIMEOUT_DAMAGE,
    WRONG_ANSWER_DAMAGE,
    ATTACK_DAMAGE,
    HEAL_AMOUNT,
    ATTACK_ARMOR_COST,
    HEAL_ARMOR_COST,
    CORRECT_ANSWER_ARMOR_REWARD
)

def apply_damage(player, damage):
    """
    Apply damage to player. Armor absorbs damage first.
    Returns actual health damage dealt.
    """
    if player.armor >= damage:
        player.armor -= damage
        return 0
    else:
        remaining_damage = damage - player.armor
        player.armor = 0
        player.health -= remaining_damage
        return remaining_damage

def handle_timeout(player):
    """Handle timeout penalty"""
    damage = apply_damage(player, TIMEOUT_DAMAGE)
    return {
        "success": False,
        "message": f"💔 {player.name} took {damage} damage!",
        "damage": damage
    }

def handle_correct_answer(player, answer):
    """Handle correct answer reward"""
    player.add_armor(CORRECT_ANSWER_ARMOR_REWARD)
    return {
        "success": True,
        "message": f"✅ CORRECT! The answer is {answer}\n🛡️  +1 Armor! Total: {player.armor}",
        "armor_gained": CORRECT_ANSWER_ARMOR_REWARD
    }

def handle_wrong_answer(player, user_answer, correct_answer):
    """Handle wrong answer penalty"""
    damage = apply_damage(player, WRONG_ANSWER_DAMAGE)
    return {
        "success": False,
        "message": f"❌ WRONG! Correct answer: {correct_answer}\n💔 {player.name} took {damage} damage!",
        "damage": damage
    }

def handle_attack(attacker, defender):
    """Handle attack action"""
    if not attacker.has_armor(ATTACK_ARMOR_COST):
        damage = apply_damage(attacker, WRONG_ANSWER_DAMAGE)
        return {
            "success": False,
            "message": f"❌ Not enough armor! (Need {ATTACK_ARMOR_COST}, have {attacker.armor})\n💔 Penalty: {attacker.name} took {damage} damage!",
            "self_damage": damage
        }
    
    attacker.spend_armor(ATTACK_ARMOR_COST)
    damage = apply_damage(defender, ATTACK_DAMAGE)
    return {
        "success": True,
        "message": f"⚔️  {attacker.name} ATTACKS!\n💥 {defender.name} took {damage} damage!",
        "damage": damage
    }

def handle_heal(player):
    """Handle heal action"""
    if not player.has_armor(HEAL_ARMOR_COST):
        damage = apply_damage(player, WRONG_ANSWER_DAMAGE)
        return {
            "success": False,
            "message": f"❌ Not enough armor! (Need {HEAL_ARMOR_COST}, have {player.armor})\n💔 Penalty: {player.name} took {damage} damage!",
            "self_damage": damage
        }
    
    player.spend_armor(HEAL_ARMOR_COST)
    healed = player.heal(HEAL_AMOUNT)
    return {
        "success": True,
        "message": f"💚 {player.name} healed {healed} HP!",
        "healed": healed
    }
