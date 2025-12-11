def game():
    print("Welcome to the game! What's your name?")
    name = input()

    print("Hello, " + name + ". Lets start our journey with some kind of randomize! Choose between 1 and 6:")

    while True:
        number = input()
        if not number.isdigit():
            print("Please enter a number.")
            continue
        number = int(number)

        if number not in range(1, 7):
            print("Number must be between 1 and 6. Try again.")
            continue

        break

    if number % 2 == 0:
        go_right()
    else:
        go_left()

def go_right():
    print("Boom! You're going to the right of the journey.")
    end_game()

def go_left():
    print("Boom! You're going to the left of the journey.")
    end_game()

def end_game():
    print("Thank you for playing! \n Do you want to play again? Yes or No?")

    while True:
        again = input()
        if again.lower() not in ["yes", "no", "y", "n"]:
            print("Invalid response. \nDo you want to play again? Yes or No?")
            continue
        elif again == "yes":
            game()
        else:
            print("Thank you for playing! Bye!")
            break

game()