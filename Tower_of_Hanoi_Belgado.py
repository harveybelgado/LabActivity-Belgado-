
def move_disk(source, target):
    disk = source.pop()  # Pop the disk from the source
    target.append(disk)  # Push it to the target
    print(f"Items compared: {disk} → swapped {disk}")  # Print the move operation
    return source, target

def tower_of_hanoi(n, source, target, auxiliary, iteration=1):
    if n == 1:
        # Move the single disk from source to target
        print(f"Iteration #{iteration}: {source} {target} {auxiliary}")
        source, target = move_disk(source, target)
        print(f"Iteration #{iteration}: {source} {target} {auxiliary}")
        return source, target, auxiliary, iteration + 1

    # Move n-1 disks from source to auxiliary using target as an auxiliary
    source, auxiliary, target, iteration = tower_of_hanoi(n - 1, source, auxiliary, target, iteration)

    # Move the nth disk from source to target
    print(f"Iteration #{iteration}: {source} {target} {auxiliary}")
    source, target = move_disk(source, target)
    print(f"Iteration #{iteration}: {source} {target} {auxiliary}")
    iteration += 1

    # Move the n-1 disks from auxiliary to target using source as auxiliary
    auxiliary, target, source, iteration = tower_of_hanoi(n - 1, auxiliary, target, source, iteration)
    return source, target, auxiliary, iteration

def main():
    n = int(input("Enter the number of disks: "))
    disks = list(range(n, 0, -1))    # Generate the initial state of the disks (largest to smallest)
    source = disks.copy()  # Copy the disks to the source rod
    target = []  # Empty target rod
    auxiliary = []  # Empty auxiliary rod

    print("Input values =", disks)
    _, target, _, _ = tower_of_hanoi(n, source, target, auxiliary)   # Call the function to solve the Tower of Hanoi
    print(f"Output values = {target}")  # Final state of the target rod


if __name__ == "__main__":
    main()
