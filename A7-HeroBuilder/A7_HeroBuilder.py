# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 7: Hero Builder Part 3
# Student Name: Akhil Nalluri
# Date: 11/04/2026
# File: A7_HeroBuilder.py
#
# Description:
# Makes Hero Builder crash-proof with exceptions and
# assertions, and proves it with plain assert tests.
# Uses: try/except/else/finally, raise, assert, file I/O
# =========================================================
#
# DEBUG NOTE:
# Bug: The program asked for the hero level twice, and the first
# prompt showed up before "All tests passed!". Also, typing 25 for
# the level was accepted.
# How I found it: I ran the program and compared my output to the
# sample output, then read through my code top to bottom. I had
# pasted my Lecture 12 get_level() plus a line that called it outside
# main(), and a second get_level() with no raise. Python used the
# second one, so out-of-range levels got through.
# How I fixed it: I deleted the extra call and the duplicate function
# and kept one get_level() that raises ValueError for 1-20.
 
import random
 
SAVE_FILE = "hero_save.txt"
 
def roll_damage(weapon, bonus=0):
       # assert, not an exception: bonus comes from OUR code (level // 5),
    # never from the user, so a negative bonus means a bug in our code.
    assert bonus >= 0, "Bonus can't be negative"
    base = random.randint(1, 10)
    total = base + bonus
    return total, f"{weapon} deals {base} + {bonus} bonus = {total} damage!"

def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100
    # A hero levels up only when earned XP meets the required amount.
    if xp_earned >= xp_needed:
        return current_level + 1
    return current_level

# We use an exception (not assert) here because this is USER input:
# int() raises ValueError on letters/decimals/blanks, and we raise our
# own ValueError for out-of-range numbers so ONE except handles both.
def get_level():
    while True:
        try:
            level = int(input("Enter hero level (1-20): "))
            if level < 1 or level > 20:
                raise ValueError("Level out of range")
            return level
        except ValueError:
            print("Invalid level. Enter a whole number from 1 to 20.")
 
# Same idea as get_level(), but 0 is allowed (the hero fled)
# and negative numbers are not.
def get_rounds():
    while True:
        try:
            rounds = int(input("Rounds fought (0 if the hero fled): "))
            if rounds < 0:
                raise ValueError("Rounds can't be negative")
            return rounds
        except ValueError:
            print("Invalid rounds. Enter a whole number, 0 or more.")

def average_damage(total, rounds):
    assert total >= 0, "Total damage can't be negative"
    try:
        return total / rounds
    except ZeroDivisionError:
        return 0

def load_hero(filename):
    hero = None
    try:
        with open(filename, "r") as f:
            line = f.read().strip()
        # A damaged file has the wrong number of fields, so this
        # line raises ValueError
        name, role, hero_id, email = line.split(",")    
    except FileNotFoundError:
        print("No saved hero found. Using a guest hero.")
    except ValueError:
        print("Save file is damaged. Using a guest hero.")
    else:
        hero = {"name": name.strip(), "role": role.strip()}    
    finally:
        print("Guild records check complete.")
    return hero

# "Round N: <message>", add the damage to a running total,
# and return the total.
def run_battle(weapon, bonus, rounds):
    total = 0
    for n in range(1, rounds + 1):
        damage, message = roll_damage(weapon, bonus)
        print(f"Round {n}: {message}")
        total = total + damage
    return total
 
def print_report(hero, level, rounds, total, average, new_level):
    print()
    print("===== BATTLE REPORT =====")
    print(f"Hero: {hero['name']} the {hero['role']}")
    print(f"Level: {level}")
    print(f"Rounds fought: {rounds}")
    print(f"Total damage: {total}")
    print(f"Average damage per round: {average:.1f}")
    if new_level > level:
        print(f"LEVEL UP! {hero['name']} is now level {new_level}!")
    print("=========================")

# Plain assert tests. No input() allowed in a test!
def test_average_normal():
    assert average_damage(30, 3) == 10
 
def test_average_zero_rounds():
    assert average_damage(25, 0) == 0
 
def test_average_negative_total():
    # To prove an error happens: call it inside try, set a flag
    # in the except, then assert on the flag AFTER the try/except.
    raised = False
    try:
        average_damage(-5, 2)
    except AssertionError:
        raised = True
    assert raised, "Negative total should have raised AssertionError"
 
def test_level_up():
    assert level_up(1, 100) == 2   # exactly enough XP (boundary)
    assert level_up(1, 99) == 1    # one short of the boundary
    assert level_up(1, 50) == 1    # not enough XP

def test_roll_damage():
    # Damage must always be the 1-10 roll plus the bonus
    for _ in range(50):
        damage, message = roll_damage("Sword", 2)
        assert 3 <= damage <= 12
        assert "Sword deals" in message
 
 
def run_tests():
    test_average_normal()
    test_average_zero_rounds()
    test_average_negative_total()
    test_level_up()
    test_roll_damage()
    print("All tests passed!")

def main():
    run_tests()
    print("Welcome to Hero Builder Part 3: Battle Report!")
    hero = load_hero(SAVE_FILE)
    if hero is None:
        hero = {"name": "Guest", "role": "Warrior"}

    level = get_level()
    rounds = get_rounds()
    bonus = level // 5

    total = run_battle("Sword", bonus, rounds)
    average = average_damage(total, rounds)
    new_level = level_up(level, total * 10)
    print_report(hero, level, rounds, total, average, new_level)
 
main()