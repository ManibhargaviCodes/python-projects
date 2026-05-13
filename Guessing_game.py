print("-----GUESSING GAME-----")
secret=6
chance=5
while chance>0:
    guess=int(input("Guess the number:"))
    if guess==secret:
        print("correct guess")
        break
    else:
        chance=chance-1
        if guess > secret:
            print("wrong guess! Try smaller number")
        else:
            print("Wrong guess! Try bigger number")
        print("chances left:",chance)
if chance == 0:
    print("GAME OVER")
