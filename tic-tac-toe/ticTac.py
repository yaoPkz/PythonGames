import random as rd
import time

player = True
winner = False
row1 = ["🔲", "🔲", "🔲"]
row2 = ["🔲", "🔲", "🔲"]
row3 = ["🔲", "🔲", "🔲"]


def mensaje(emoji):
    if emoji == "⭕":
        print("You win 😁")
    else:
        print("You lose 🤮")


def end():
    # Check horizontal wins
    if row1[0] == row1[1] == row1[2] and row1[0] != "🔲":
        return True
    elif row2[0] == row2[1] == row2[2] and row2[0] != "🔲":
        return True
    elif row3[0] == row3[1] == row3[2] and row3[0] != "🔲":
        return True

    # Check vertical wins
    if row1[0] == row2[0] == row3[0] and row1[0] != "🔲":
        return True
    elif row1[1] == row2[1] == row3[1] and row1[1] != "🔲":
        return True
    elif row1[2] == row2[2] == row3[2] and row1[2] != "🔲":
        return True

    # Check diagonal wins
    if row1[0] == row2[1] == row3[2] and row1[0] != "🔲":
        return True
    elif row1[2] == row2[1] == row3[0] and row1[2] != "🔲":
        return True

    return False

def pc():
    return rd.randint(1,9)

def valid(x):
    a = True
    if x == 1 and row1[0] == "🔲":
        row1[0] = emoji
    elif x == 2 and row1[1] == "🔲":
        row1[1] = emoji
    elif x == 3 and row1[2] == "🔲":
        row1[2] = emoji
    elif x == 4 and row2[0] == "🔲":
        row2[0] = emoji
    elif x == 5 and row2[1] == "🔲":
        row2[1] = emoji
    elif x == 6 and row2[2] == "🔲":
        row2[2] = emoji
    elif x == 7 and row3[0] == "🔲":
        row3[0] = emoji
    elif x == 8 and row3[1] == "🔲":
        row3[1] = emoji
    elif x == 9 and row3[2] == "🔲":
        row3[2] = emoji
    else:
        return False
    return True

print("Board:")
print("1 | 2 | 3")
print("4 | 5 | 6")
print("7 | 8 | 9")

while not winner:
    if player:
        emoji = "⭕"
        try:
            x = int(input(f"Player {emoji}, choose a square (1-9): "))
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 9.")
            continue

        if valid(x) == False:
            print("Invalid move. Please choose an empty square.")
            continue
    else:
        emoji = "❌"
        x = pc()
        while valid(x) == False:
            x = pc()
        print(f"Pc {emoji}, turn")
        time.sleep(1)

    winner = end()
    player = not player

    # Print the board
    print(f"{' | '.join(row1)}")
    print(f"{' | '.join(row2)}")
    print(f"{' | '.join(row3)}")

    if winner:
        mensaje(emoji)
        break

