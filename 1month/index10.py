# типы:
#str- строка '' ""
#int - integer - целое число
#float - число с остатками
# bool -true false
# list - списки [] изменяемый тип данных, который может хранить разные типы
# dict - dictionary -словари{key:value} нет индексов, есть только ключи, также изменяемый тип данных
contacts = {
    'Aman':'0700700700',
    'Asiya': '0500500500',
    'Asinat': '0200200200',
}
while True:
    print("1-добавление\n2-удаление\n3-показать\n0-стоп")
    choice = input("Выберите действие:")
    if choice == '1':
        name = input("Введите имя:")
        phone = input("Введите номер:")
        if len(phone)== 9:
            contacts[name]= phone
            print(contacts)
        else:
            print("Номер должен быть из 9 цифр")
    elif choice == '2':
        name =input("Введите имя для удаления:")
        del contacts[name] # удаление по ключу
        print(contacts)
    elif choice == '3':
        for name, phone in contacts.items():
            print(f"Имя: {name}Телефон: +996{phone}") 
    elif choice == '0':         
       break
#######
login = input("Введите логин:")
password = input("Введите пароль: ")
birthage = int(input("Введите ваш год рождения"))
dict = {
    "Login": login,
    "Password": password,
    "Age": 2025-birthage
    }
while True:
    choice = input("Выберите действие: 1-посмотреть, 2-изменить,3-выход:")
    if choice == '1':
        print(dict)
    elif choice == "2":
        oldpassword = input("Введите старый пароль:")
        if oldpassword == password:
            choice2 = input("Что изменить 1-login, 2-password, 3-birthage:") 
            if choice2 == "1":
                newlogin = input('newlogin:')
                dict["Login"]=newlogin
            elif choice2 == "2":
                newpassword = input('newpassword:') 
                dict["Password"] = newpassword
            elif choice2 == "3":
                newbirthage = input('newbirthage:') 
                dict["Age"] = newbirthage 
            else:
                print("Ошибка")
    elif choice == "3":
        print("Good bye") 
        break                          

