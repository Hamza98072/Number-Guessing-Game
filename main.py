def play_game():
    print("welcome ti the number guessing game!")
    random_number= generate_random_number():
    attemps=0
    while true:
        guess = get_user_guess()
        attems += 1
        if guess<random_number:
            print("too low !try again.")
            elif guess > random_number:
                print("too high !try again.")
                else:
                    print("congratulation! you guessed the number in {attemps}attemps.")
                    break