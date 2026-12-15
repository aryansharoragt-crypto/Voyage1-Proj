def write():
    with open("weights.txt", "a") as file:
        file.write(input("Enter weights: ") + "\n")

def read():
    with open("weights.txt", "r") as file:
        lines = file.read().splitlines()

    for i, weight in enumerate(lines):
        print(f"Weight {i+1}: {weight}")

def remove(position):
    with open("weights.txt", "r") as file:
        lines = file.readlines()

    if 1 <= position <= len(lines):
        removed = lines.pop(position-1)
        with open("weights.txt", "w") as file:
            file.writelines(lines)
        print(f"Removed weight: {removed}")
    else: 
        print("Invalid position. Please enter a valid weight number.")
    

def loop():
    while True:
        choice = input("Enter 'write' to write a new weight or 'read' to read current weights or 'remove' to remove a weight: ")
        if choice == 'write':
            write()
        elif choice == 'read':
            read()
        elif choice == 'remove':
            try:
                position = int(input("Enter the position of the weight to remove: "))
                remove(position)
            except ValueError:
                print("Invalid Input. Please enter a valid number.")
        else:
            print("Invalid choice. Please enter 'write' or 'read' or 'remove'.")
loop()