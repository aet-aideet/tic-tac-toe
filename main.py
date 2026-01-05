import random

def print_welcome_msg():
    print("Welcome to the finest Tic-Tac-Toe game!")
    print()

def print_help():
    print()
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
    print("It's a draw...")

def get_field(p_fields, c_fields, field_nr) -> str:
    if (p_fields & field_nr) > 0:
        return "X"
    elif (c_fields & field_nr) > 0:
        return "O"
    return " "

def print_board(p_fields, c_fields):
    print(
      "", get_field(p_fields, c_fields, 1),
      "|", get_field(p_fields, c_fields, 2),
      "|", get_field(p_fields, c_fields, 4)
    )
    print("---+---+---")
    print(
      "", get_field(p_fields, c_fields, 8),
      "|", get_field(p_fields, c_fields, 16),
      "|", get_field(p_fields, c_fields, 32)
    )
    print("---+---+---")
    print(
      "", get_field(p_fields, c_fields, 64),
      "|", get_field(p_fields, c_fields, 128),
      "|", get_field(p_fields, c_fields, 256)
    )

def won(fields) -> bool:
    strikes = [7, 56, 448, 73, 146, 292, 273, 84]  
    for strike in strikes:
        if (strike & fields) == strike:
            return True
    return False

def over(p_fields, c_fields) -> bool:
    return p_fields | c_fields == 511

def players_move(p_fields, c_fields) -> int:
    while True:
        print()
        p_in = input("""Make your turn ('h' for help):""")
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

def computer_move(p_fields, c_fields, strength) -> int:
    # get free fields
    free_fields = []
    for f in range(9):
        field_nr = 1 << f
        if get_field(p_fields, c_fields, field_nr) == " ":
            free_fields.append(field_nr)

    # check for computer strike options
    if strength > 0:
        for field_nr in free_fields:
            if won(c_fields + field_nr):
                return c_fields + field_nr

    # check for players strike options (prevent loosing the game)
    if strength > 1:
        for field_nr in free_fields:
            if won(p_fields + field_nr):
                return c_fields + field_nr

    # check if middle field is still free
    if strength > 2:
        if 16 in free_fields:
            return c_fields + 16

    # choose free field by random
    return c_fields + random.choice(free_fields)

def select_computers_strenght() -> int:
    strength_messages = [
        "Ok, i will let you win...",
        "Ok, i will be nice to you...",
        "Ok, i will try to win...",
        "Ok, i will beat you up..."
    ]
    while True:
        p_in = input("Select the computer's strength (0 - 3):")
        try:
            strength = int(p_in)
            if strength < 0 or strength > 3:
                raise ValueError
            print(strength_messages[strength])
            print()
            return strength
        except ValueError:
            print("Please enter a valid strength!")


def main():
    player_fields = 0
    computer_fields = 0

    print_welcome_msg()
    strength = select_computers_strenght() 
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

        computer_fields = computer_move(player_fields, computer_fields, strength)
        print()
        print("I made my move:")
        print_board(player_fields, computer_fields)
        if won(computer_fields):
            print_loose_msg()
            exit(0)


if __name__ == "__main__":
    main()
