# Video Game Questionnaire

print("What is your favourite video game series?")
print("1. Crash Bandicoot")
print("2. Mario")
print("3. Sonic")
print("4. Final Fantasy")

choice = input("Enter your choice: ")

if choice == "1":
    print("\nWhich Crash Bandicoot game did you play first?")
    print("1. Crash Bandicoot")
    print("2. Crash Bandicoot 2")
    print("3. Crash Bandicoot 3")
    print("4. Other")

    firstGame = input("Enter your choice: ")

elif choice == "2":
    print("\nWhich Mario game did you play first?")
    print("1. Super Mario Bros.")
    print("2. Super Mario World")
    print("3. Super Mario 64")
    print("4. Other")

    firstGame = input("Enter your choice: ")

elif choice == "3":
    print("\nWhich Sonic game did you play first?")
    print("1. Sonic the Hedgehog")
    print("2. Sonic the Hedgehog 2")
    print("3. Sonic Adventure")
    print("4. Other")

    firstGame = input("Enter your choice: ")

elif choice == "4":
    print("\nWhich Final Fantasy game did you play first?")
    print("1. Final Fantasy")
    print("2. Final Fantasyt VII")
    print("3. Final Fantasy X")
    print("4. Other")

    firstGame = input("Enter your choice: ")

else:
    print("Invalid choice.")

favouriteGame = input("\nWhat is your favourite game of all time? ")

print("Great choice, that's a classic!")
