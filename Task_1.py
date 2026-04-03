'''Dice Rolling Game'''
import random

def get_number_for_roll_dice():
    
    while True:
        try:
            num = int(input("How many dice would you like to roll? "))
            if num <= 0:
                print("Enter a value greater than 0.")
            else:
                return num
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def roll_dice(num_dice):
    """Roll the dice and return a list of results."""
    return [random.randint(1, 6) for _ in range(num_dice)]


def main():
    print("Welcome to the Dice Rolling Game!")
    
    roll_count = 0
    total_dice_rolled = 0

    while True:
        num_dice = get_number_for_roll_dice()
        results = roll_dice(num_dice)

        roll_count += 1  # Increment roll session count
        total_dice_rolled += num_dice  # Increment total dice rolled

        # Show results
        print("\nResult:", ", ".join(map(str, results)))
        print("Total:", sum(results))
        print(f"Roll Session Count: {roll_count}")
        print("-" * 30)

        again = input("Roll again? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            break

    # Session summary
    print("\n Session Summary")
    print(f"Total roll sessions: {roll_count}")
    print(f"Total dice rolled: {total_dice_rolled}")
    print("Thanks for playing!")


if __name__ == "__main__":
    main()