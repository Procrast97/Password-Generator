import random

numbers = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
symbols = ["@", "#", "$", "%", "^", "&", "*"]
alphabet = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
            "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z",
            "a", "b", "c", "d", "e", "f", "g", "h", "i", "j" , "k" , "l" , "m" ,
            "n" , "o" , "p" , "q" , "r" , "s" ,"t", "u", "v", "w", "x", "y", "z"]

generate = True

while generate:
    password = []
    print("Password Generator")
    num_numbers = int(input("Amount of numbers: "))
    num_symbols = int(input("Amount of symbols: "))
    num_alphabet = int(input("Amount of alphabet: "))

    if num_numbers > 5 or num_symbols > 5 or num_alphabet > 10:
        print("The amount of numbers/symbols/alphabet indicated are to much. We only allow numbers (5), symbols (5), alphabet (10).")
    else:
        for i in range(num_numbers):
            random_num = numbers[random.randint(0, len(numbers) - 1)]
            password.append(random_num)

        for i in range(num_symbols):
            random_symbol = symbols[random.randint(0, len(symbols) - 1)]
            password.append(random_symbol)

        for i in range(num_alphabet):
            random_alphabet = alphabet[random.randint(0, len(alphabet) - 1)]
            password.append(random_alphabet)

        # print(password)
        random.shuffle(password)
        # print(password)
        string_password = "".join(password)

        print(f"Your generated password is: {string_password}")
        diff_password = input("Do you want to generate another password? (y/n): ")
        if diff_password == "y":
            pass
        else:
            break







