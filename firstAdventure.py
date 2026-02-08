name = input("Enter your name: ")
print("Hello", name, "welcome to my game!")

should_we_play = input("Do you want to play? ").lower()

if should_we_play == "yes" or should_we_play == "y":
    print("Let's play!")

    direction = input("Which direction do you want to go? (left/right): ").lower()
    if direction == "left" or direction == "l":
        print("You go left and find a river!")
        swim_or_cross = input(
            "Do you want to swim across or wait for a boat? (swim/wait): "
        ).lower()
        if swim_or_cross == "swim" or swim_or_cross == "s":
            print("You swim across the river and find a treasure!")
        elif swim_or_cross == "wait" or swim_or_cross == "w":
            print("You wait for a boat and find a treasure!")
        else:
            print("Invalid input, you lose!")
    elif direction == "right" or direction == "r":
        print("You go right and find a monster!")
        fight_or_run = input("Do you want to fight or run? (fight/run): ").lower()
        if fight_or_run == "fight" or fight_or_run == "f":
            print("You fight the monster and win!")
        elif fight_or_run == "run" or fight_or_run == "r":
            print("You run away and find a treasure!")
        else:
            print("Invalid input, you lose!")
    else:
        print("Invalid input, you lose!")

else:
    print("Maybe next time!")
