def AND_gate(a, b):
    return a & b

def OR_gate(a, b):
    return a | b

def NOT_gate(a):
    return 1 - a

def NAND_gate(a, b):
    return 1 - (a & b)

def NOR_gate(a, b):
    return 1 - (a | b)

def XOR_gate(a, b):
    return a ^ b

def XNOR_gate(a, b):
    return 1 - (a ^ b)

while True:
    # DIGITAL LOGIC GATE SIMULATOR

    # Display menu
    print("===== DIGITAL LOGIC GATE SIMULATOR =====")
    print("1. AND")
    print("2. OR")
    print("3. NOT")
    print("4. NAND")
    print("5. NOR")
    print("6. XOR")
    print("7. XNOR")
    print("8. Display Truth Tables")


 # Take gate selection
    while True:
        try:
            choice = int(input("Select an option (1-8): "))

            if choice >= 1 and choice <= 8:
                break
            else:
                print("Invalid choice! Select a gate from 1 to 7.")

        except ValueError:
            print("Please enter a number!")

    # Take input A only for two-input gates
    if choice != 8:
        while True:
            try:
                a = int(input("Enter input A (0 or 1): "))

                if a == 0 or a == 1:
                    break
                else:
                    print("Invalid input! Enter 0 or 1.")

            except ValueError:
                print("Please enter a number!")

    # Take input B only for two-input gates
    if choice != 3 and choice != 8:
         while True:
            try:
                b = int(input("Enter input B (0 or 1): "))

                if b == 0 or b == 1:
                    break
                else:  
                    print("Invalid input! Enter 0 or 1.")

            except ValueError:
                print("Please enter a number!")

    # Calculate output

    if choice == 1:
        output = AND_gate(a, b)
        gate = "AND"

    elif choice == 2:
        output = OR_gate(a, b)
        gate = "OR"

    elif choice == 3:
        output = NOT_gate(a)
        gate = "NOT"

    elif choice == 4:
        output = NAND_gate(a, b)
        gate = "NAND"

    elif choice == 5:
        output = NOR_gate(a, b)
        gate = "NOR"

    elif choice == 6:
        output = XOR_gate(a, b)
        gate = "XOR"

    elif choice == 7:
        output = XNOR_gate(a, b)
        gate = "XNOR"
    
    elif choice == 8:
        print("\n===== TRUTH TABLE =====\n")

        print(f"{'A':<5}{'B':<5}{'AND':<6}{'OR':<5}{'NOT':<6}{'NAND':<6}{'NOR':<5}{'XOR':<5}{'XNOR'}")

        for a in range(2):
            for b in range(2):
                AND = AND_gate(a, b)
                OR = OR_gate(a, b)
                NOT = NOT_gate(a)
                NAND = NAND_gate(a, b)
                NOR = NOR_gate(a, b)
                XOR = XOR_gate(a, b)
                XNOR = XNOR_gate(a, b)

                print(f"{a:<5}{b:<5}{AND:<6}{OR:<5}{NOT:<6}{NAND:<6}{NOR:<5}{XOR:<5}{XNOR}")

        print("\nTruth table completed. Exiting simulator!")
        break

    else:
        print("Invalid gate selection!")

    # Display result
    if choice == 8:
        pass

    elif output is not None:
        print("\nSelected Gate:", gate)
        print("Output:", output)

        # Your simulator code here

    again = input("Do you want to simulate another gate? (yes/no): ").lower()

    if again == "no":
        print("Thank you for using the simulator!")
        break

    elif again == "yes":
        continue

    else:
        print("Invalid choice! Please enter yes or no.")
        break