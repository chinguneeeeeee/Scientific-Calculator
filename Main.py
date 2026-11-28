"""Scientific Calculator Application.

A unified, console-based scientific calculator supporting basic arithmetic
evaluation, combinatorics (factorial, combinations, permutations), and
configurable decimal precision.

GitHub: https://github.com/chinguneeeeeee/Scientific-Calculator/
"""

__author__ = "Chinguun Tuguldur"


def get_valid_int(prompt, min_val=None, max_val=None):
    """Prompt the user until a valid integer within optional bounds is given.

    Args:
        prompt (str): The message displayed to the user.
        min_val (int, optional): The minimum acceptable integer value.
        max_val (int, optional): The maximum acceptable integer value.

    Returns:
        int: The validated integer entered by the user.
    """
    is_valid = False
    value = 0

    while not is_valid:
        raw_input = input(prompt).strip()
        try:
            value = int(raw_input)
            if min_val is not None and value < min_val:
                print(f"Input error: Please enter a number >= {min_val}.")
            elif max_val is not None and value > max_val:
                print(f"Input error: Please enter a number <= {max_val}.")
            else:
                is_valid = True
        except ValueError:
            print("Input error: Please enter a valid whole number.")

    return value


def display_menu(menu_id):
    """Display the requested calculator menu to the console.

    Args:
        menu_id (int): 1 for Main Menu, 2 for Combinatorics, 3 for Settings.
    """
    if menu_id == 1:
        print("\nMain Menu:")
        print("1. Basic Equations\n"
              "2. Combinatorics\n"
              "3. Settings\n"
              "4. Exit the calculator\n")
    elif menu_id == 2:
        print("\nCombinatorics Menu:")
        print("1. Factorial (n!)\n"
              "2. Combination (nCr)\n"
              "3. Permutation (nPr)\n"
              "4. Help\n"
              "5. Go back to the main menu\n")
    elif menu_id == 3:
        print("\n--- Settings ---")


def evaluate_equation(equation, precision):
    """Evaluate a mathematical expression string using eval().

    Restricts built-in functions inside eval() for basic security and handles
    runtime errors gracefully without crashing.

    Args:
        equation (str): The arithmetic equation entered by the user.
        precision (int): Number of decimal places for formatting the result.
    """
    if not equation.strip():
        print("Input error: Equation cannot be empty.")
        return

    try:
        # Disable built-ins in eval() to limit execution to math expressions
        answer = eval(equation, {"__builtins__": None}, {})
        if isinstance(answer, (int, float)):
            print(f"{equation} = {answer:.{precision}f}")
        else:
            print("Invalid input: Expression must evaluate to a number.")
    except ZeroDivisionError:
        print("Math error: Cannot divide by zero.")
    except (SyntaxError, NameError, TypeError, ValueError):
        print("Invalid equation. Use numbers and operators (+, -, *, /, **).")
    except OverflowError:
        print("Math error: Result is too large to calculate.")


def calculate_factorial(n):
    """Calculate the factorial of a non-negative integer iteratively.

    Args:
        n (int): A non-negative integer.

    Returns:
        int: The factorial of n (n!).
    """
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def calculate_combination(n, r):
    """Calculate and display the combination (nCr) of two integers.

    Args:
        n (int): Total number of items.
        r (int): Number of items to choose (0 <= r <= n).
    """
    # Use symmetry nCr == nC(n-r) to minimize loop iterations
    effective_r = min(r, n - r)
    numerator = 1
    denominator = 1

    for i in range(n, n - effective_r, -1):
        numerator *= i
    for i in range(1, effective_r + 1):
        denominator *= i

    answer = numerator // denominator
    print(f"{n}C{r} is equal to {answer}")


def calculate_permutation(n, r):
    """Calculate and display the permutation (nPr) of two integers.

    Args:
        n (int): Total number of items.
        r (int): Number of items to arrange (0 <= r <= n).
    """
    answer = calculate_factorial(n) // calculate_factorial(n - r)
    print(f"{n}P{r} is equal to {answer}")


def run_combinatorics_menu():
    """Run the interactive combinatorics submenu until the user goes back."""
    choice = 0

    while choice != 5:
        display_menu(2)
        choice = get_valid_int("Select the method to use (1-5): ", 1, 5)

        if choice == 1:
            n = get_valid_int("Enter a non-negative integer (n): ", min_val=0)
            print(f"{n}! is equal to {calculate_factorial(n)}")
        elif choice == 2:
            n = get_valid_int("Enter the total items (n >= 0): ", min_val=0)
            r = get_valid_int("Enter the chosen items (r >= 0): ", min_val=0)
            print()
            if n >= r:
                calculate_combination(n, r)
            else:
                print("Input error: 'r' cannot be greater than 'n'.")
        elif choice == 3:
            n = get_valid_int("Enter the total items (n >= 0): ", min_val=0)
            r = get_valid_int("Enter the arranged items (r >= 0): ", min_val=0)
            print()
            if n >= r:
                calculate_permutation(n, r)
            else:
                print("Input error: 'r' cannot be greater than 'n'.")
        elif choice == 4:
            print("\nCombinatorics Help:\n"
                  "1. Factorial: n! = n * (n - 1) * ... * 1\n"
                  "   Example: 5! = 120 (Note: 0! = 1)\n"
                  "2. Combination: nCr = n! / (r! * (n - r)!)\n"
                  "   Example: 3C2 = 3\n"
                  "3. Permutation: nPr = n! / (n - r)!\n"
                  "   Example: 7P7 = 5040\n"
                  "Note: 'n' must always be greater than or equal to 'r'.")
        elif choice == 5:
            print("\nReturning to the main menu...")


def run_settings_menu(current_precision):
    """Allow the user to update the decimal precision setting.

    Args:
        current_precision (int): The current decimal precision value.

    Returns:
        int: The updated decimal precision value.
    """
    display_menu(3)
    print(f"Current decimal precision: {current_precision}")
    new_precision = get_valid_int(
        "Enter new decimal precision (0-10): ", min_val=0, max_val=10
    )
    print(f"Decimal precision updated to {new_precision}.")
    return new_precision


def display_exit_message(user_name):
    """Display a personalized exit message.

    Args:
        user_name (str): The name of the user.
    """
    print(f"\nGoodbye, {user_name}! Have a nice day!")


def main():
    """Run the main scientific calculator program loop."""
    user_name = input("Enter your name: ").strip()
    if not user_name:
        user_name = "User"

    print(f"Hello {user_name}, welcome to the scientific calculator.\n")
    print("=" * 30 + " CALCULATOR " + "=" * 30)

    decimal_precision = 2
    choice = 0

    while choice != 4:
        display_menu(1)
        choice = get_valid_int("Enter your choice (1-4): ", 1, 4)

        if choice == 1:
            equation = input("Please enter the equation: ")
            print()
            evaluate_equation(equation, decimal_precision)
        elif choice == 2:
            run_combinatorics_menu()
        elif choice == 3:
            decimal_precision = run_settings_menu(decimal_precision)
        elif choice == 4:
            display_exit_message(user_name)

    print("=" * 30 + " CALCULATOR " + "=" * 30)


if __name__ == "__main__":
    main()