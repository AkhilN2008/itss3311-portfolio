# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: Akhil 
# Date: 09/21/26
# File: StudentGradeBook.py
#
# Description:
# Looks up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================

gradebook = {
    "Demo Avery": [80, 90, 100],
    "Demo Morgan": [70, 80, 90, 100],
    "Demo Riley": [60, 70, 80],
}

name = input("Enter a student's name: ")

if name in gradebook:
    scores = gradebook[name]

    average = sum(scores) / len(scores)
    highest = max(scores)

    above_count = 0
    for s in scores:
        if s > average: 
            above_count = above_count + 1

    sorted_scores = sorted(scores, reverse=True)  # new list, original order unchanged

    print(f"{name}: {scores}")
    print(f"Average: {average:.2f}")
    print(f"Highest: {highest}")
    print(f"Scores above average: {above_count}")
    print(f"Sorted (highest to lowest): {sorted_scores}")

else:
    print(name, "is not in the grade book.")
    choice = input(f"Would you like to add {name}? Enter Y or N: ")

    if choice.upper() == "Y":
        raw_scores = input(f"Enter {name}'s scores, separated by commas: ")

        pieces = raw_scores.split(",")
        scores = []
        for piece in pieces:
            scores.append(int(piece.strip()))

        gradebook[name] = scores
        print(name, "added!")

        average = sum(scores) / len(scores)
        highest = max(scores)

        above_count = 0
        for s in scores:
            if s > average:
                above_count = above_count + 1

        sorted_scores = sorted(scores, reverse=True)

        print(f"{name}: {scores}")
        print(f"Average: {average:.2f}")
        print(f"Highest: {highest}")
        print(f"Scores above average: {above_count}")
        print(f"Sorted (highest to lowest): {sorted_scores}")
