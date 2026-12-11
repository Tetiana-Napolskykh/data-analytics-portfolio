
# Airport Baggage Check-in
# Learning project: conditional statements, operators and calculations

# CONSTANTS
MAX_WEIGHT_B_KG = 32
MAX_WEIGHT_E_KG = 23
MAX_SIZE_CM = 203
OVERWEIGHT_FEE = 50
OVERSIZE_FEE = 75

# Process baggage check-in for 10 passengers
for i in range(1, 11):
    print(f"Person #{i} is next")
    # Get input from the user
    ticket_class = input("Ticket class (economy/business): ")  # str
    weight_kg = float(input("Bag weight, kg: "))               # float
    length_cm = int(input("Length, cm: "))                     # int
    width_cm = int(input("Width, cm: "))                       # int
    height_cm = int(input("Height, cm: "))                     # int

    # Calculate total baggage size (L + W + H)
    size_cm = length_cm + width_cm + height_cm

    # Check if the ticket class is valid

    # Alternative approach:
    # if ticket_class == "economy" or ticket_class == "business":

    # Shorter approach using the 'in' operator:
    if ticket_class in ("economy", "business"):

        # Select the weight allowance based on ticket class

        # Alternative approach using if/else:
        # if ticket_class == "business":
        #     allowance_kg = MAX_WEIGHT_B_KG
        # else:
        #     allowance_kg = MAX_WEIGHT_E_KG

        # Shorter approach: Ternary Operator
        allowance_kg = MAX_WEIGHT_B_KG if ticket_class == "business" else MAX_WEIGHT_E_KG

        # Initialize the extra fee
        fee = 0

        # Check for excess baggage weight
        if weight_kg > allowance_kg:

            # Full assignment:
            # fee = fee + OVERWEIGHT_FEE

            # Shorter assignment (syntactic sugar):
            fee += OVERWEIGHT_FEE

            print(f"Overweight: {weight_kg - allowance_kg} kg over the {allowance_kg} kg allowance (+{OVERWEIGHT_FEE} EUR)")

        # Check for excess baggage size
        if size_cm > MAX_SIZE_CM:
            fee += OVERSIZE_FEE
            print(f"Oversize: {size_cm} cm, the standard is {MAX_SIZE_CM} cm (+{OVERSIZE_FEE} EUR)")

        # Display the final fee

        # Alternative approach:
        # if fee == 0:
        #     print("Accepted! No extra fees.")
        # else:
        #     print(f"Accepted. Extra fee: {fee} EUR")

        # Shorter approach using Boolean evaluation:
        if fee:
            print("Extra fee:", fee, "EUR")
        else:
            print("Accepted! No extra fee.")

    else:
        # Display an error message for an invalid ticket class
        print("Unknown ticket class!")
