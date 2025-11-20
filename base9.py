# math game
import random

while True:
    print("1. Main")
    print("2. Quit")
    cois = int(input("= "))
    if cois == 1:
        print("--level--")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")
        print("4. Extreme")
        play = int(input("= "))

        if play == 1:
            x = random.randint(1, 10)
            y = random.randint(1, 10)
            print("level easy")
            print(x, "+", y)
            ans = int(input("= "))
            if ans == x + y:
                print("the answer is", x + y)
                print("yes u got it")
            else:
                print("try again!")

        elif play == 2:
            x = random.randint(10, 50)
            y = random.randint(10, 50)
            print("level medium")
            print(x, "-", y)
            ans = int(input("= "))
            if ans == x - y:
                print("the answer is", x - y)
                print("yes u got it")
            else:
                print("try again!")

        elif play == 3:
            x = random.randint(5, 15)
            y = random.randint(2, 10)
            print("level hard")
            print(x, "*", y)
            ans = int(input("= "))
            if ans == x * y:
                print("the answer is", x * y)
                print("yes u got it")
            else:
                print("try again!")

        elif play == 4:
            x = random.randint(10, 100)
            y = random.randint(1, 10)
            print("level extreme")
            print(x, "/", y)
            ans = float(input("= "))
            correct = round(x / y, 2)
            if round(ans, 2) == correct:
                print("the answer is", correct)
                print("yes u got it")
            else:
                print("try again!")

        else:
            print("invalid level")

    else:
        print("thx for playing")
        break