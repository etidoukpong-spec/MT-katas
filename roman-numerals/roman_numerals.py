def convert_to_numerals(number):

    # values = [
    #     (1, "I"),
    #     (5, "V"),
    #     (10, "X"),
    #     (50, "L"),
    #     (100, "C")
    #     (500, "D")
    #     (1000, "M"),
    # ]

    # ones = 0
    # tens = 0

    if number == 0:
        return "Invalid operation"
    if number >= 10:
        return calculate_vertical_addition(number)
    
    return calculate_horizontal_addition(number)

    
def calculate_vertical_addition(number):
    return 'X' * int(number/10)

def calculate_horizontal_addition(number):
    return 'I' * number

