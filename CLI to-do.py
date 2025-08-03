print('Welcome to the to-do list Manager!')
print('Choose an option:')

options={1:'Add a task',2:'View tasks',3:'Mark task as done',4:'Delete task',5:'Exit'}

task=[] #for adding tasks
running=True

while running:
    print('\nChoose an option: ')
    for key,value in options.items():
        print(f"{key}.{value}") #it will print the options for the user

    try:
        user_input=int(input('Enter your choice:')) #it will let the user to enter his choice
    except ValueError:
        print('Please enter a valid number.') #if the user enters the invalid value
        continue

    if user_input==1:
        task_input=input('Enter a task: ') #it will let the user to enter a task
        task.append({'task':task_input,'done':False}) #it adds the task into task[]
        print('task added')
    elif user_input==2:
        if not task: # if there is no task it will print no task added
            print('No task added')
        else:
            for i, t in enumerate(task, start=1): # we use the enumerate function for printing both the index and task
                print(f"{i}. {t['task']}")
    elif user_input==3:
        if not task:
            print('No tasks to be marked as done.')
        else:
            for i, t in enumerate(task, start=1):
                if t['done']: # if the task is done the status is marked as done or else if the task is not done then it will be marked as done
                    status = "✅ Done"
                else:
                    status = "❌ Not Done"
                print(f"{i}. {t['task']}[{status}]")
            index=int(input('Enter the task to be marked as done:')) #it lets the user to input the index which is to be marked as done
            if 1<=index<=len(task): # condition for the index like it should be between 1 and the length of the total task
                task[index-1]['done']=True
                print('Task marked as done.')
            else:
                print('Invalid task number.')
    elif user_input==4:
        if not task:
            print('No task to be deleted')
        else:
            for i,t in enumerate(task,start=1):
                print(f"{i}.{t['task']}")
            index=int(input('Enter the task which is to be deleted'))
            if 1<=index<=len(task):
                removed=task.pop(index-1)
                print(f"Deleted task:{removed['task']}")
            else:
                print('Invalid task number')
    elif user_input==5:
        print('Exiting to the to-do list manager, Goodbye!')
        running=False
    else:
        print('Invalid Choice, Please choose between 1 to 5')

