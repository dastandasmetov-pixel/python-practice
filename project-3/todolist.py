tasks=[]
s=True

while True:
    print("Menu:")
    print("1. Show to-do list")
    print("2. Add a new task")
    print("3. Delete a task")
    print("4. Mark a task as done")
    print("5. Edit a task")
    print("6. Toggle showing completed tasks")
    print("7. Exit")
    a=int(input("Enter your choice: "))
    if a==1:
        print("To-Do List:")
        i=1
        for task in tasks:
            if task[1] == True:
                print(str(i) + ". [x] " + task[0])
            else:
                print(str(i) + ". [ ] " + task[0])
            i = i + 1
    elif a==2:
        b=input("Enter the new task: ")
        tasks.append([b, False])
        print("Task added!")
    elif a==3:
        print(tasks)
    elif a==4:
        n= int(input("Enter the task number to mark as done: "))
        tasks[n - 1][1] = True
        print(f"Marked task {n} as done")

    elif a==5:
        c= int(input("Enter the task number to edit: "))
        t= input("Enter the new description: ")
        tasks[c-1][0] =t
        print("Task updated!")
    elif a==6:

        if s== True:
            s= False
            print("Hiding completed tasks.")
        else:
            s= True
            print("Showing completed tasks.")

    elif a==7:
        print('Exiting program. Goodbye!')
        break
