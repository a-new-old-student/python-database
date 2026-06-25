import time

database = {}

print("""Enter an action.
      """)

while True:
    print("|menu|")
    uinpact = input("--- ").lower().strip()
    print("")

    if uinpact in ("add", "delete", "replace", "database", "exit"):
        if uinpact == "add":
            print("|Enter key|")
            uinpkey = input("--- ")
            print("|Enter value|")
            uinpval = input("--- ")
            database[uinpkey] = uinpval
            print("")

        elif uinpact == "delete":
            if database == {}:
                print("The datebase is empty.")
            else:
                print("|Everything contained in the datebase|")
                for key, value in database.items():
                    print(f"{key}: {value}")
                print("Який key хочете видалити?")
                while True:
                    uinpdel = input("--- ")
                    if uinpdel in database:
                        del database[uinpdel]
                        print("Успішно видалено")
                        break
                    else:
                        print("Те що ви написали такого немає")
                        uinpdel = input("--- ")

        elif uinpact == "replace":
            print("Введіть в якому key ви хочете змінити values?")
            uinpkey = input("--- ")
            while True:
                if uinpkey in database:
                    print("Введіть який valuse ви хочете")
                    uinprepval = input("--- ")
                    while True:
                        if uinprepval == database[uinpkey]:
                            print(f"Такий values вже є у {uinpkey}.")
                            uinprepval = input("--- ")
                        else:
                            database[uinpkey] = uinprepval
                            print("Успішно змінено")
                            break
                else:   
                    print("Такого key немає")
                    uinpkey = input("--- ")

        elif uinpact == "datebase":
            for key, value in database.items():
                print("Ось як виглядає ваша база наних")
                print(f"{key}: {value}")

                    


        elif uinpact == "exit":
            print("Прощавай")
            time.sleep(2)
            break
    
    else:
        print("Немає такої дії.")
        

                
                    
                    
                

    


