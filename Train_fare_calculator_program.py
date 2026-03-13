# Train Fare Calculator
# Objective: Calculate total train ticket price based on distance and passenger type using functions.

def get_distance():
    distance = float(input("Enter distance to travel (km): "))
    return distance


def get_passenger_type():
    print("Passenger Types:")
    print("1. Adult")
    print("2. Child (50% discount)")
    print("3. Senior Citizen (30% discount)")
    choice = int(input("Enter passenger type (1-3): "))
    return choice


def calculate_price(distance, choice):
    price_per_km = 5
    total_price = distance * price_per_km

    if choice == 2:
        total_price *= 0.5
    elif choice == 3:
        total_price *= 0.7
    elif choice != 1:
        print("Invalid passenger type! Calculating as Adult.")

    return total_price


def show_price(distance, choice, total_price):
    print("\nTrain Ticket Details")
    print("-------------------")
    print("Distance (km):", distance)
    passenger_types = {1: "Adult", 2: "Child", 3: "Senior Citizen"}
    p_type = passenger_types.get(choice, "Adult")
    print("Passenger Type:", p_type)
    print("Total Price:", total_price)


def main():
    distance = get_distance()
    choice = get_passenger_type()
    total_price = calculate_price(distance, choice)
    show_price(distance, choice, total_price)


main()
