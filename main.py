
def print_welcome_msg():
    print("Welcome to the finest Tic-Tac-Toe game!")
    print("")

def print_help():
    print("")
    print("Enter the number of the field you want to set:")
    print(" 1 | 2 | 3")
    print("---+---+---")
    print(" 4 | 5 | 6")
    print("---+---+---")
    print(" 7 | 8 | 9")
    print("or type 'q' to quit the game.")
    
def print_win_msg():
    print("You won the game!")

def print_loose_msg():
    print("You lost the game, what a shame!")

def print_draw_msg():
    print("The game is drawn...")

def print_board():
    print(" X | O |")
    print("---+---+---")
    print(" O | X | O")
    print("---+---+---")
    print("   | O | X")

def players_move():
    while True:
        print("")
        p_in = input("""your turn ('h' for help):""")
        if p_in == 'q':
            print("Bye, bye you little chicken")
            exit(0)

        if p_in == 'h':
            print_help()
            continue

        try:
            field = int(p_in)
            if field < 1 or field > 9:
                raise ValueError
            break
        except ValueError:
            print("Please enter a valid field number!")

def computer_move():
    print("")

def won() -> bool:
    return False

def over() -> bool:
    return False

def main():
    print_welcome_msg()
    print_board()

    while True:
        players_move()
        print_board()
        if won():
            print_win_msg()
            exit(0)
        if over():
            print_draw_msg()
            exit(0)

        computer_move()
        print("I made my move:")
        print_board()
        if won():
            print_loose_msg()
            exit(0)


if __name__ == "__main__":
    main()
