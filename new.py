while True:
    print ("======TASK MANAGER====== \n1.Add task \n2.Show all tasks \n3.Delete task \n0.Exit")
    choice = input ("Choice action: ")
    if choice == "0":
        print ("Clossing...")
        break
    elif choice == "1":
        task = input("White your task:")
        with open("tasks.txt", "a") as file:
            file.write(task + "\n")
    elif choice == "2":
        with open("tasks.txt", "r") as file:
            cont = file.read()
            print("Your tasks:", cont)
    