def tower_of_hanoi(n, source, auxiliary, destination):

    # Base Case
    if n == 1:
        print("Move disk 1 from", source, "to", destination)
        return

    # Move n-1 disks from source to auxiliary
    tower_of_hanoi(n-1, source, destination, auxiliary)

    # Move the largest disk from source to destination
    print("Move disk", n, "from", source, "to", destination)
    # Move n-1 disks from auxiliary to destination
    tower_of_hanoi(n-1, auxiliary, source, destination)


n = int(input("Enter number of disks: "))

tower_of_hanoi(n, 'A', 'B', 'C')





def under(name, vill, dist):
    print(name)
    print(vill)
    print(dist)

under("Megha", "Bankura", "Pirirchak")