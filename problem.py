"""Math problem generation"""

import random
from config import (
    DIFFICULTY_ROUND_INTERVAL,
    MAX_DIFFICULTY,
    BASE_MAX_NUMBER,
    DIFFICULTY_NUMBER_INCREMENT
)

def calculate_difficulty(round_num):
    """Calculate difficulty level based on round number"""
    return min(round_num // DIFFICULTY_ROUND_INTERVAL + 1, MAX_DIFFICULTY)

def generate_problem(round_num):
    """
    Generate a random math problem based on current round.
    Returns tuple of (problem_string, correct_answer)
    """
    difficulty = calculate_difficulty(round_num)
    max_num = BASE_MAX_NUMBER + (difficulty * DIFFICULTY_NUMBER_INCREMENT)
    
    num1 = random.randint(1, max_num)
    num2 = random.randint(1, max_num)
    operator = random.choice(["+", "-", "*", "/"])
    
    if operator == "+":
        answer = num1 + num2
    elif operator == "-":
        answer = num1 - num2
    elif operator == "*":
        answer = num1 * num2
    else:  # division
        num2 = random.randint(1, 10)  # Keep divisor smaller
        answer = round(num1 / num2, 2)
    
    problem = f"{num1} {operator} {num2}"
    return problem, answer

def check_answer(user_input, correct_answer, tolerance=0.01):
    """
    Check if user's answer is correct.
    Returns tuple of (is_correct, user_answer_float or None)
    """
    try:
        user_answer = float(user_input)
        is_correct = abs(user_answer - correct_answer) < tolerance
        return is_correct, user_answer
    except ValueError:
        return False, None
