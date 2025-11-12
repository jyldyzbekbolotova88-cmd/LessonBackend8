students = {
    "Aman":{"age":16,"grade":4.8, "subject": "Математика"},
    "Asiya":{"age":17,"grade":4.5, "subject": "Английский"}
}
while True:
    print("""
    #Добавляет   
    #Запрашивает удалет     
    #Выводит инфу      
    #Изменить возраст балл или любимый предмет,
    # Завершает программу""" )
    choice = input("Выберите действие:")
    if choice == '1':
        name = input("Имя:").title().strip()
        if len(name)>16:
            print("Имя должно быть не больше 16 символов")
            continue
        if len(name)<3:
            print("Имя больше 3х символов")
            continue
        try:
            age = int(input("Возраст:"))
        except ValueError:
            print("Пишите только числа")
            continue
        ball = float(input("Балл:")) 
        subject =input("Любимый предмет:")
        students[name] = {'Возраст':age,"Балл":ball,"Любимый предмет":subject}
        print(f"Добавлен{name} в наш список") 
    elif choice == '2':
        name = input("Имя:").title().strip()
        if name in students:
            del students[name]
            print(students)
        else:
            print("Нет такого студента")
    elif choice == '3':
            for name, data in students.items():
                print(f"Имя:{name}/Возраст:{data['age']}лет\  Балл:{data['grade']} баллов/ любимый :{data['subject']}предмет")
    elif choice == '4':
            option = input("поменять 1-возраст,2-балл,3-предмет:")
            if option == '1':
                students[name]['age'] = int(input("Введите возраст:"))
            elif option == '2':
                students[name]['grade'] = int(input("Введите балл:"))
            elif option == '3':
                students[name]['subject'] = int(input("Введите предмет:"))
            else:
                print("Нет такого имени")          
    elif choice == '5':
            break                 