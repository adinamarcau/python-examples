import logging as log

values:dict = {0:'exit', 1:'tijeras',2: 'piedra', 3: 'papel', 4: "print_menu"}
errors: dict = {'VALUE_ERROR':100, 'OUT_OF_VALUES_ERROR': 101}


def menu():
    print_menu()
    while True:
        try:
            user_a = int(input("select option user a: "))

            if user_a not in values:
                print("ERROR: invalid option \n")
                continue

            user_b = int(input("select option user b: "))

            if user_b not in values:
                print("ERROR: invalid option \n")
                continue

            if values.get(user_a) == 'print_menu' or values.get(user_b) == 'print_menu':
                print_menu()
                continue

            return values.get(user_a), values.get(user_b)

        except ValueError as e:
            print("ERROR: Only numbers allowed \n")
            return errors.get('VALUE_ERROR'), errors.get('VALUE_ERROR')

def print_menu():
    screen_width = 25
    border = '|-----------------------|'


    print(border)
    print('| Options:              |')

    for key, value in values.items():
        line = f'| {key}) {value}'
        line += ' ' * (screen_width - len(line) -1)
        print(line + '|')

    print(border)



def evaluate(selected_value_user_a:str, selected_value_user_b:str):

    USER_A_WIN_MESSAGE = '|   USER A WON!!!  | \n'
    USER_B_WIN_MESSAGE = '|   USER B WON!!!  | \n'


    if selected_value_user_a == selected_value_user_b:
        print('empate')
    elif selected_value_user_a == 'tijeras' and selected_value_user_b == 'piedra':
        print(USER_B_WIN_MESSAGE)
    elif selected_value_user_a == 'piedra' and selected_value_user_b == 'tijeras':
        print(USER_A_WIN_MESSAGE)
    elif selected_value_user_a == 'papel' and selected_value_user_b == 'tijeras':
        print(USER_B_WIN_MESSAGE)
    elif selected_value_user_a == 'tijeras' and selected_value_user_b == 'papel':
        print(USER_A_WIN_MESSAGE)
    elif selected_value_user_a == 'piedra' and selected_value_user_b == 'papel':
        print(USER_B_WIN_MESSAGE)
    elif selected_value_user_a == 'papel' and selected_value_user_b == 'piedra':
        print(USER_A_WIN_MESSAGE)

def main():

    while True:
        selected_value_user_a, selected_value_user_b = menu()

        if selected_value_user_a == 'exit' or selected_value_user_b == 'exit':
            exit()

        if selected_value_user_a not in errors or selected_value_user_b not in errors:
            evaluate(selected_value_user_a, selected_value_user_b)



if __name__ == "__main__":
    main()