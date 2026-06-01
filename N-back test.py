import random
import time

def main():
    # Define N
    print("N is the number of letters behind the current letter you need to match. N should be a minimum of 1.")
    N = int(input("What do you want N to be? "))
    while N < 1:
        print("Please choose a valid number")
        N = input("What do you want N to be? (Minimum is 1)")

    time.sleep(0)
    # Print sequence of letters
    letters = ['C', 'H', 'K', 'L', 'Q', 'S', 'R', 'T']

    # Keep track of listed letters
    current_list = []

    keep_playing = True
    while keep_playing:
        clear_terminal()
        random_letter = random.randint(0, 7)
        current_list.append(letters[random_letter])
        print(letters[random_letter])

        stop = input("Stop? Type y/n \n").lower()

        if stop == "y":
            keep_playing = False
    if len(current_list) < N + 1:
        print("Incorrect")
    elif current_list[-1] == current_list[-1 - N]:
        print("You win!")
    else:
        print("Incorrect")


def clear_terminal():
    for i in range(50):
        print("")


if __name__ == "__main__":
    main()