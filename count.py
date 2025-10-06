def calculate_average():
    numbers = []
    while True:
        user_input = input("Enter a number (or type 'done' to finish): ")
        if user_input.lower() == 'done':
            break
        try:
            number = float(user_input)
            numbers.append(number)
        except ValueError:
            print("That's not a valid number. Try again.")

    if numbers:
        average = sum(numbers) / len(numbers)
        print(f"The average is: {average}")
    else:
        print("No numbers were entered.")

calculate_average()
