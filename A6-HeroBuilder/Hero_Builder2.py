# ITSS 3311 - Assignment 6: Hero Builder Part 2
# Student Name: Akhil
# Date: October 12, 2026
# Description: Adds regex validation and file save/load to Hero Builder.
import re
import random

def create_hero(name, role="Warrior"):
    return name + " the " + role

def roll_damage(weapon, bonus=0):
    base = random.randint(1, 10)
    total = base + bonus
    return total, f"{weapon} deals {base} + {bonus} bonus = {total} damage!"

def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100
    if xp_earned >= xp_needed:
        return current_level + 1
    return current_level

def is_valid_name(name):
    # This pattern allows only uppercase/lowercase letters and spaces.
    return bool(re.fullmatch(r"[A-Za-z ]+", name))

def is_valid_id(code):
    # Exactly 3 letters must be followed by exactly 3 digits.
    return bool(re.fullmatch(r"[A-Za-z]{3}\d{3}", code))

def is_valid_email(email):
    # Requires text before/after @ and a period in the domain.
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[A-Za-z]+", email))

loaded = False

# Try reading the save file first so the program will not crash on first run.
try:
    with open("hero_save.txt", "r") as f:
        line = f.read()

    choice = input("Saved hero found. Load it? (Y/N): ")
    if choice.upper() == "Y":
        name, role, hero_id, email = line.split(",")
        print(f"Welcome back, {name} the {role}! "
              f"(ID: {hero_id}, Email: {email})")
        loaded = True

except FileNotFoundError:
    print("No saved hero found. Let's create one!")

# Only create a new hero when the player did not load the saved one.
if not loaded:
    name = input("Enter hero name: ")
    while not is_valid_name(name):
        print("Invalid name -- letters and spaces only. Try again.")
        name = input("Enter hero name: ")

    hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")
    while not is_valid_id(hero_id):
        print("Invalid ID -- use 3 letters followed by 3 digits.")
        hero_id = input("Enter hero ID: ")

    email = input("Enter guild email: ")
    while not is_valid_email(email):
        print("Invalid email -- use something@something.something.")
        email = input("Enter guild email: ")

    role = "Warrior"
    description = create_hero(name, role)
    print(description + " has entered the realm!")

    # Write all four hero values on one comma-separated line.
    with open("hero_save.txt", "w") as f:
        f.write(name + "," + role + "," + hero_id + "," + email)

    print("Hero saved!")