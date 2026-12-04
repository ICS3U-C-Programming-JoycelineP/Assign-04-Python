#!/usr/bin/env python3
# Created by: JoycelineP
# Created on: December 1 2026
# This program displays the multiplication table from 0 to 10 for a positive integer.


def main():
    # Display initial greeting to the user
    print(
        "Welcome to Joyceline’s Multiplication Table Generator program "
        "that displays the multiplication table from 0 to 10 for any "
        "positive integer you enter."
    )

    # Initialize product variable to 0
    product = 0

    # Loop to allow the user to run the program multiple times
    while True:
        print("")
        # Get positive_int_as_string from the user
        positive_int_as_string = input("Enter a positive integer: ")

        # Try converting positive_int_as_string to an integer
        try:
            positive_int = int(positive_int_as_string)

            # Check if positive_int is greater than 0
            if positive_int > 0:
                print("")

                # Loop counter from 0 to 10 to calculate and display the table
                for counter in range(0, 11, 1):
                    product = positive_int * counter
                    print("{} X {} = {}".format(positive_int, counter, product))
            else:
                # Tell the user to enter a number greater than 0
                print("Please enter a positive integer greater than 0.")
        except ValueError:
            # Catch invalid non-integer input and display an error message
            print("{} is not a valid integer.".format(positive_int_as_string))

        # Ask the user if they want to try again
        print("")
        play_again = input("Would you like to try again? (y/n): ")

        # End the loop and program if the user does not enter 'y' or 'Y'
        if play_again != "y" and play_again != "Y":
            print("Thank you for using the program!")
            break


if __name__ == "__main__":
    main()
