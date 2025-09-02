 ## ==== Calculator_With_History====
#Feature 
# 01 Cakcultion
# 02 History save in file
# 03 show in file
# 04  clean memory
## creeate a file
History_file = "History.txt"

def show_history():
    try:
        with open(History_file, "r") as file:
            line = file.readlines()
        if len(line) == 0:
            print("No history found.")
        else:
            for lines in reversed(line):
                print(lines.strip())
    except FileNotFoundError:
        print("No history file found.")

def clear_history():
    open(History_file, 'w').close()
    print("History cleared.")

def save_To_history(equation, result):
    with open(History_file, 'a') as file:
        file.write(equation + " = " + str(result) + "\n")

def calculate(user_input):
    part = user_input.split()
    if len(part) != 3:
        print("Invalid input. Use format: number operator number")
        return
    try:
        num1 = float(part[0])
        op = part[1]
        num2 = float(part[2])

        if op == "+":
            result = num1 + num2
        elif op == "-":
            result = num1 - num2
        elif op == "*":
            result = num1 * num2
        elif op == "/":
            if num2 == 0:
                print("You can't divide by zero.")
                return
            result = num1 / num2
        else:
            print("Invalid operator.")
            return

        if result == int(result):
            result = int(result)
        print("Result:", result)
        save_To_history(user_input, result)

    except ValueError:
        print("Invalid number input.")

def main():
    print("--- SIMPLE CALCULATOR (WITH HISTORY) ---")
    while True:
        user_input = input("Enter calculation (+ - * /), 'history', 'clear', or 'exit': ")
        if user_input == "exit":
            print("Goodbye")
            break
        elif user_input == "history":
            show_history()
        elif user_input == "clear":
            clear_history()
        else:
            calculate(user_input)

main()
