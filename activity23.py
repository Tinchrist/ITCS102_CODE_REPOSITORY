#anime - concept
shonen = []
korean = []
isekai = []
adventure = []
fantasy = []

while True:
    ans = input("Do you watch or read any anime ? yes / no --->").lower()

    if ans == "yes":
        print("What kind of anime do you watch or read --->")
        print("1 shonen\n2 isekai\n3 fantasy\n4 adventure\n5 thriller")

        choice = int(input("Input -->  "))

        if choice == 1:
            print("SHONEN")
            title = input("Please input the title of the ANIME -->  ")
            shonen.append(title)
            print("List of SHONEN")
            print(shonen)
            con = input("Do you want to CONTINUE? -->  ").lower()
            if con == "yes":
                continue
            else:
                break   
                
        rem = input('Do you want to remove something? yes/no ').lower()
            if rem == 'yes':
                title = input(' Enter the anime that you want to remove: ')
                shonen.remove(title)
                print(shonen)
            else:
                break


        elif choice == 2:
            print("ISEKAI")
            title = input("Please input the title of the ANIME -->  ")
            isekai.append(title)
            print("List of ISEKAI")
            print(isekai)
            con = input("Do you want to CONTINUE? -->  ").lower()
            if con == "yes":
                continue
            else:
                break   
                
        elif choice == 3:
            print("FANTASY")
            title = input("Please input the title of the ANIME -->  ")
            fantasy.append(title)
            print("List of FANTASY")
            print(fantasy)
            con = input("Do you want to CONTINUE? -->  ").lower()
            if con == "yes":
                continue
            else:
                break   

        elif choice == 4:
            print("ADVENTURE")
            title = input("Please input the title of the ANIME -->  ")
            adventure.append(title)
            print("List of ADVENTURE")
            print(adventure)
            con = input("Do you want to CONTINUE? -->  ").lower()
            if con == "yes":
                continue
            else:
                break       
                
        elif choice == 5:
            print("THRILLER")
            title = input("Please input the title of the ANIME -->  ")
            thriller.append(title)
            print("List of THRILLER")
            print(thriller)
            con = input("Do you want to CONTINUE? -->  ").lower()
            if con == "yes":
                continue
            else:
                break                  

        else:
            print("INVALID ANSWER.")
    else:
        break
