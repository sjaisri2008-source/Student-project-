students = []

while True:
    print("\n1.Add 2.View 3.Update 4.Delete 5.Exit")
    ch = input("Choose: ")

    if ch == "1":
        name = input("Name: ")
        roll = input("Roll: ")
        students.append({"name": name, "roll": roll})

    elif ch == "2":
        for s in students:
            print(s)

    elif ch == "3":
        roll = input("Roll to update: ")
        for s in students:
            if s["roll"] == roll:
                s["name"] = input("New name: ")

    elif ch == "4":
        roll = input("Roll to delete: ")
        students = [s for s in students if s["roll"] != roll]

    elif ch == "5":
        break
