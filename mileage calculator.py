def calculate_mileage():
    print("Arsh's Fuel Efficiency Calculator")
    
    try:
        # Taking user input
        distance = float(input("Enter the distance traveled (e.g., in miles or km): "))
        fuel_used = float(input("Enter the fuel consumed (e.g., in gallons or liters): "))

        # Preventing division by zero
        if fuel_used <= 0:
            print("Error: Fuel consumed must be greater than zero.")
            return

        # Calculation
        mileage = distance / fuel_used

        # Displaying the result rounded to 2 decimal places
        print(f"\nYour vehicle's mileage is: {mileage:.2f} units per fuel volume.")
        
    except ValueError:
        print("Invalid input! Please enter numerical values only.")

if __name__ == "__main__":
    calculate_mileage()
