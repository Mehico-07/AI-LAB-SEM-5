a = ["1", "2", "3",
     "4", "5", "6",
     "7", "8", "9"]

for i in range(9):

    print(a[0], a[1], a[2])
    print(a[3], a[4], a[5])
    print(a[6], a[7], a[8])

    if i % 2 == 0:
        p = "X"
    else:
        p = "O"

    n = int(input("Player " + p + " enter position: "))

    a[n - 1] = p

    if (a[0] == a[1] == a[2] or
        a[3] == a[4] == a[5] or
        a[6] == a[7] == a[8] or
        a[0] == a[3] == a[6] or
        a[1] == a[4] == a[7] or
        a[2] == a[5] == a[8] or
        a[0] == a[4] == a[8] or
        a[2] == a[4] == a[6]):

        print("Player", p, "wins")
        break

else:
    print("Draw")
