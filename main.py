
"""
Electrical Engineering Calculator
Project 1 - GitHub Portfolio
"""

def ohms_law():
    print("\n--- OHM'S LAW ---")
    print("1. Calculate Voltage")
    print("2. Calculate Current")
    print("3. Calculate Resistance")

    choice = input("Choose an option: ")

    try:
        if choice == "1":
            current = float(input("Enter current (A): "))
            resistance = float(input("Enter resistance (Ohms): "))
            print(f"Voltage = {current * resistance:.2f} V")

        elif choice == "2":
            voltage = float(input("Enter voltage (V): "))
            resistance = float(input("Enter resistance (Ohms): "))

            if resistance == 0:
                print("Resistance cannot be zero.")
            else:
                print(f"Current = {voltage / resistance:.2f} A")

        elif choice == "3":
            voltage = float(input("Enter voltage (V): "))
            current = float(input("Enter current (A): "))

            if current == 0:
                print("Current cannot be zero.")
            else:
                print(f"Resistance = {voltage / current:.2f} Ohms")

        else:
            print("Invalid choice.")

    except ValueError:
        print("Please enter valid numbers.")


def electrical_power():
    print("\n--- ELECTRICAL POWER ---")

    try:
        voltage = float(input("Enter voltage (V): "))
        current = float(input("Enter current (A): "))

        power = voltage * current

        print(f"Power = {power:.2f} Watts")
        print(f"Power = {power / 1000:.3f} kW")

    except ValueError:
        print("Please enter valid numbers.")


def series_resistance():
    print("\n--- SERIES RESISTANCE ---")

    try:
        values = input("Enter resistances separated by spaces: ")
        resistances = [float(x) for x in values.split()]

        if not resistances or any(r < 0 for r in resistances):
            print("Enter at least one non-negative resistance.")
            return

        total = sum(resistances)
        print(f"Total Resistance = {total:.2f} Ohms")

    except ValueError:
        print("Please enter valid numbers.")


def parallel_resistance():
    print("\n--- PARALLEL RESISTANCE ---")

    try:
        values = input("Enter resistances separated by spaces: ")
        resistances = [float(x) for x in values.split()]

        if not resistances or any(r <= 0 for r in resistances):
            print("Enter positive resistance values.")
            return

        total = 1 / sum(1 / r for r in resistances)

        print(f"Equivalent Resistance = {total:.2f} Ohms")

    except ValueError:
        print("Please enter valid numbers.")


def energy_consumption():
    print("\n--- ENERGY CONSUMPTION ---")

    try:
        power = float(input("Enter appliance power (Watts): "))
        hours = float(input("Enter usage per day (hours): "))
        days = float(input("Enter number of days: "))

        if power < 0 or hours < 0 or days < 0:
            print("Values cannot be negative.")
            return

        energy = (power * hours * days) / 1000

        print(f"Energy consumed = {energy:.2f} kWh (units)")

    except ValueError:
        print("Please enter valid numbers.")


def electricity_bill():
    print("\n--- ELECTRICITY BILL ESTIMATOR ---")

    try:
        units = float(input("Enter electricity consumed (kWh): "))
        rate = float(input("Enter price per unit (Rs): "))

        if units < 0 or rate < 0:
            print("Values cannot be negative.")
            return

        bill = units * rate

        print(f"Estimated Electricity Bill = Rs. {bill:.2f}")
        print("Note: Fixed charges and taxes are not included.")

    except ValueError:
        print("Please enter valid numbers.")


def main():
    while True:
        print("\n" + "=" * 42)
        print("     ELECTRICAL ENGINEERING CALCULATOR")
        print("=" * 42)

        print("1. Ohm's Law Calculator")
        print("2. Electrical Power Calculator")
        print("3. Series Resistance")
        print("4. Parallel Resistance")
        print("5. Energy Consumption")
        print("6. Electricity Bill Estimator")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ")

        if choice == "1":
            ohms_law()
        elif choice == "2":
            electrical_power()
        elif choice == "3":
            series_resistance()
        elif choice == "4":
            parallel_resistance()
        elif choice == "5":
            energy_consumption()
        elif choice == "6":
            electricity_bill()
        elif choice == "7":
            print("Thank you for using the calculator!")
            break
        else:
            print("Invalid choice. Please select 1-7.")


if __name__ == "__main__":
    main()
