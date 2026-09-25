room = {
    "A": "Dirty",
    "B": "Dirty"
}

position = "A"

def display():
    print("Room A:", room["A"])
    print("Room B:", room["B"])
    print("Vacuum is in:", position)
    print()

def vacuum_agent():
    global position

    if room[position] == "Dirty":
        print("Action: Clean", position)
        room[position] = "Clean"
    else:
        if position == "A":
            position = "B"
            print("Action: Move A to B")
        else:
            position = "A"
            print("Action: Move B to A")

print("VACUUM CLEANER AGENT")
print()

while True:
    display()

    if room["A"] == "Clean" and room["B"] == "Clean":
        print("Goal Achieved!")
        print("Both rooms are clean.")
        break

    vacuum_agent()
