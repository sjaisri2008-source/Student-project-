import json

file = "tasks.json"

while True:
    print("\n1.Add 2.View 3.Delete 4.Exit")
    ch = input("Choose: ")

    try:
        with open(file, "r") as f:
            tasks = json.load(f)
    except:
        tasks = []

    if ch == "1":
        task = input("Enter task: ")
        tasks.append(task)

    elif ch == "2":
        for i, t in enumerate(tasks, 1):
            print(i, t)

    elif ch == "3":
        num = int(input("Enter number: "))
        if 0 < num <= len(tasks):
            tasks.pop(num - 1)

    elif ch == "4":
        break

    with open(file, "w") as f:
        json.dump(tasks, f)
