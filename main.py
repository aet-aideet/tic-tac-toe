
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

def get_field(p_fields, c_fields, field_nr) -> str:
    if (p_fields & field_nr) > 0:
        return "X"
    elif (c_fields & field_nr) > 0:
        return "O"
    return " "

def print_board(p_fields, c_fields):
    print(" " + get_field(p_fields, c_fields, 1) + " | " + get_field(p_fields, c_fields, 2) + " | " + get_field(p_fields, c_fields, 4))
    print("---+---+---")
    print(" " + get_field(p_fields, c_fields, 8) + " | " + get_field(p_fields, c_fields, 16) + " | " + get_field(p_fields, c_fields, 32))
    print("---+---+---")
    print(" " + get_field(p_fields, c_fields, 64) + " | " + get_field(p_fields, c_fields, 128) + " | " + get_field(p_fields, c_fields, 256))

def players_move(p_fields, c_fields) -> int:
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
            field_nr = int(p_in)
            if field_nr < 1 or field_nr > 9:
                raise ValueError
            field_nr = 1 << (field_nr - 1)
            if not get_field(p_fields, c_fields, field_nr) == " ":
                print("Please choose an empty field!")
                continue
            return p_fields + field_nr
        except ValueError:
            print("Please enter a valid field number!")




def computer_move(p_fields, c_fields) -> int:
    for f in range(8):
        field_nr = 1 << f
        if get_field(p_fields, c_fields, field_nr) == " ":
            return c_fields + field_nr
    exit(1)


def won(fields) -> bool:
    strikes = [7, 56, 448, 73, 146, 292, 273, 84]  
    for strike in strikes:
        if (strike & fields) == strike:
            return True
    return False

def over(p_fields, c_fields) -> bool:
    return p_fields | c_fields == 511

def main():
    player_fields = 0
    computer_fields = 0

    print_welcome_msg()
    print_board(player_fields, computer_fields)

    while True:
        player_fields = players_move(player_fields, computer_fields)
        print_board(player_fields, computer_fields)
        if won(player_fields):
            print_win_msg()
            exit(0)
        if over(player_fields, computer_fields):
            print_draw_msg()
            exit(0)

        computer_fields = computer_move(player_fields, computer_fields)
        print("I made my move:")
        print_board(player_fields, computer_fields)
        if won(computer_fields):
            print_loose_msg()
            exit(0)


if __name__ == "__main__":
    main()
