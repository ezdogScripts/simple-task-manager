import os
os.system("clear")
tasks = []
with open ("tasks.txt", "r") as file:
    rawtasks = file.readlines()
for line in rawtasks:
    tasks.append(line.strip())
while True:
    print ("======TASK MANAGER====== \n1.Add task \n2.Show all tasks \n3.Delete task \n0.Exit \n=======================")
    choice = input ("Choice action: ")
    if choice == "0":
        print ("Clossing...")
        os.system("clear")
        break
    elif choice == "1":
        os.system("clear")
        task = input("White your task: ").strip()
        if task:
            with open ("tasks.txt", "a") as file:
                file.write(task + "\n")
            tasks.clear()
            with open ("tasks.txt", "r") as file:
                rawtasks = file.readlines()
            for line in rawtasks:
                tasks.append(line.strip())
            os.system("clear")
            print ("Task added!")
            input ("Press enter to continue...")
            os.system("clear")
        else:
            os.system("clear")
            print ("Task cannot be empty!")
            input ("Press enter to continue...")
            os.system("clear")
    elif choice == "2":
        os.system("clear")
        for index, task in enumerate(tasks, start=1):
            print (f"{index}. {task}")
        input ("Press enter to continue...")
        os.system("clear")
    elif choice == "3": 
        os.system("clear")
        if not tasks:
            os.system("clear")
            print ("You dont have tasks now")
            input ("Press enter to continue...")
            os.system("clear")
            continue
        else:
            print ("Your tasks: \n")
            for index, task in enumerate(tasks, start=1):
                print (f"{index}. {task}")
                choice_task = input("Write task number, what you want to delete: ")
            if not choice_task.isdigit():
                os.system("clear")
                print ("Please enter a valid number!")
                input ("Press enter to continue...")
                os.system("clear")
                continue
            num = int(choice_task)
            if num < 1 or num > len(tasks):
                os.system("clear")
                print ("There is no task with this number!")
                input ("Press enter to continue...")
                os.system("clear")
            else:
                task_index = num - 1
                tasks.pop (task_index)
                with open ("tasks.txt", "w") as file:
                    for t in tasks:
                        file.write(t + "\n")
                os.system("clear")
                print ("Task deleted!")
                input ("Press enter to continue...")
                os.system("clear")
    else: 
        os.system("clear")
        print ("Invalid choice, try again.")
        input ("Press enter to continue...")
        os.system("clear")