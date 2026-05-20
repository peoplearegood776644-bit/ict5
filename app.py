while True:
    print("\n=== Car Company Selection ===")
    print("1 . Ford")
    print("2 . Tesla")
    print("3 . Toyota")
    print("0 . Exit")
    
    try:
        n = int(input("Select a company (number): "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    if n == 0:
        print("Exiting the program. Goodbye!")
        break

    elif n == 1:
        print("\nAvailable models for Ford")
        print("1 . Mustang EcoBoost")
        print("2 . F-150 Lightning")
        try:
            n2 = int(input("Select a model for specs: "))
            if n2 == 1:
                print("\n--- Specification for Mustang EcoBoost ---")
                print("Engine:         2.3L EcoBoost 4-Cylinder")
                print("Horsepower:     315 hp")
                print("Transmission:   10-Speed Automatic")
                print("Starting Price: $30,920")
            elif n2 == 2:
                print("\n--- Specification for F-150 Lightning ---")
                print("Engine:         Dual Electric Motor")
                print("Horsepower:     462 hp")
                print("Transmission:   Single-Speed")
                print("Starting Price: $54,995")
            else:
                print("Invalid model selection.")
        except ValueError:
            print("Invalid input. Expected a number.")

    elif n == 2:
        print("\nAvailable models for Tesla")
        print("1 . Model 3")
        print("2 . Model S")
        try:
            n2 = int(input("Select a model for specs: "))
            if n2 == 1:
                print("\n--- Specification for Model 3 ---")
                print("Engine:         Electric Motor")
                print("Horsepower:     271 hp")
                print("Transmission:   Single-Speed")
                print("Starting Price: $38,990")
            elif n2 == 2:
                print("\n--- Specification for Model S ---")
                print("Engine:         Dual Electric Motor")
                print("Horsepower:     670 hp")
                print("Transmission:   Single-Speed")
                print("Starting Price: $74,990")
            else:
                print("Invalid model selection.")
        except ValueError:
            print("Invalid input. Expected a number.")

    elif n == 3:
        print("\nAvailable models for Toyota")
        print("1 . Camry")
        print("2 . RAV4 Hybrid")
        try:
            n2 = int(input("Select a model for specs: "))
            if n2 == 1:
                print("\n--- Specification for Camry ---")
                print("Engine:         2.5L 4-Cylinder")
                print("Horsepower:     203 hp")
                print("Transmission:   8-Speed Automatic")
                print("Starting Price: $26,420")
            elif n2 == 2:
                print("\n--- Specification for RAV4 Hybrid ---")
                print("Engine:         2.5L 4-Cylinder + Electric Motor")
                print("Horsepower:     219 hp")
                print("Transmission:   ECVT")
                print("Starting Price: $31,725")
            else:
                print("Invalid model selection.")
        except ValueError:
            print("Invalid input. Expected a number.")

    else:
        print("Invalid company selection. Please try again.")
