import random as rd

def win(user,pc):
    if (user == "r" and pc == "s") or (user == "p" and pc == "r") or (user == "s" and pc == "p"):
        return  True
    else:
        return False

def emoji(letter):
    if letter == 's':
        return "✂️"
    elif letter == "r":
        return "🪨"
    elif letter == 'p':
        return "🧻"

def play():
    for i in range(5):
        user = input ("'r' for Rock, 'p' for Paper, 's' for Scissors: ")
        
        if user not in ['r', 'p', 's']:
            print("Invalid input")
            continue
        
        pc = rd.choice(['r','p','s'])
        if user == pc :
            print(f"pc:{emoji(pc)} you:{emoji(user)}")
            print("tied")

        else:
            if win(user,pc) == True:
                print(f"pc:{emoji(pc)} you:{emoji(user)}")
                print("you win 😁")
            else:
                print(f"pc:{emoji(pc)} you:{emoji(user)}")
                print("you lose 💩")


play()
