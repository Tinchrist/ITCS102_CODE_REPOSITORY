#anime - concept
shonen = []
korean = []
isekai = []
adventure = []
fantasy = []
thriller = []


while True:
    ans = input("Do you watch or read any anime ? yes / no --->").lower()

    if ans == "yes":
        print("What kind of anime do you watch or read --->")
        print("1 shonen\n2 isekai\n3 fantasy\n4 adventure\n5 thriller")

        choice = int(input("Input -->  "))

        if choice == 1:
            print (' Genre: Shonen')
            title = input(' \n Please input the title of the anime---> ')
            shonen.append(title)
            print(' List of Shonen: ')
            print(shonen)
            con = input(' Do you wish to continue? yes/no ').lower()
            if con == 'yes':
                continue

            rem = input('Do you want to remove something? yes/no ').lower()
            if rem == 'yes':
                title = input(' Enter the anime that you want to remove: ')
                shonen.remove(title)
                print(shonen)
            else:
                break

        elif choice == 2:
                print (' Genre: Isekai')
                title = input('\n Please input the title of the anime---> ')
                isekai.append(title)
                print(' List of Isekai: ')
                print(isekai)
                con = input(' Do you wish to continue? yes/no ').lower()
                if con == 'yes':
                    continue
                    
            rem = input('Do you want to remove something? yes/no ').lower()
            if rem == 'yes':
                title = input(' Enter the anime that you want to remove: ')
                isekai.remove(title)
                print(isekai)
            else:
                break
                
        elif choice == 3:
                print (' Genre: Fantasy')
                title = input('\n Please input the title of the anime---> ')
                fantasy.append(title)
                print(' List of Fantasy: ')
                print(fantasy)
                con = input(' Do you wish to continue? yes/no ').lower()
                if con == 'yes':
                    continue
                    
            rem = input('Do you want to remove something? yes/no ').lower()
            if rem == 'yes':
                title = input(' Enter the anime that you want to remove: ')
                fantasy.remove(title)
                print(fantasy)
            else:
                break
                
        elif choice == 4:
                print (' Genre: Adventure')
                title = input('\n Please input the title of the anime---> ')
                adventure.append(title)
                print(' List of Adventure: ')
                print(adventure)
                con = input(' Do you wish to continue? yes/no ').lower()
                if con == 'yes':
                    continue
                    
            rem = input('Do you want to remove something? yes/no ').lower()
            if rem == 'yes':
                title = input(' Enter the anime that you want to remove: ')
                adventure.remove(title)
                print(adventure)
            else:
                break
                
        elif choice == 5:
                print (' Genre: Thriller')
                title = input('\n Please input the title of the anime---> ')
                thriller.append(title)
                print(' List of Thriller: ')
                print(thriller)
                con = input(' Do you wish to continue? yes/no ').lower()
                if con == 'yes':
                    continue
                    
            rem = input('Do you want to remove something? yes/no ').lower()
            if rem == 'yes':
                title = input(' Enter the anime that you want to remove: ')
                thriller.remove(title)
                print(thriller)
            else:
                break
                
        else:
            print('INVALID choice')
    else:
        break
