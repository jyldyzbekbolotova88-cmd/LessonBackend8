airline = {
    "Бишкек - Дубай": {"econom": 4, "business": 2, "price_econom": 15000, "price_business": 30000, "продано": 0},
    "Ош - Москва": {"econom": 3, "business": 1, "price_econom": 12000, "price_business": 25000, "продано": 0},
}
passagir = {}
total = []
while True:
    print("""
    1. добавлять
    2. изменять
    3. удалять
    4. искать, покупать билеты
    5. отменять покупку 
    6. смотреть статистику.
    """)
    choice = input("Выберите действие: ")
    if choice == '1':
        name = input("Название рейса: ").strip().title()
        if name in airline:
            print("Такой рейс есть")
        else:
            econom = int(input("Эконом: "))
            business = int(input("Бизнес: "))
            price_econom = int(input("Цена эконом: "))
            price_business = int(input("Цена бизнес: "))
            prodano = int(input("Продано: "))
            print({name}, {"econom": econom, "business": business, "price_econom": price_econom, "price_business": price_business, "продано":prodano},)
            print(f"Успешно добавлено {name}") 
    elif  choice == '2':
        newairline = input("Рейс:")
        newclass = input("Класс: ")
        newseat = int(input("Место: "))
        newprice = int(input("Цена: "))
        print(f"{newairline}, |Новый тариф: {newclass},\ Место: {newseat}/новая цена: {newprice}")         
    elif choice == '3':
        name = input("Название рейса: ").strip().title()
        if name in airline:
            del airline[name]
            print(f"Успешно удалено {name}")
        else:
            print("Нет такого рейса")
    elif choice == '4':
        nameClient = input("Ваше имя: ")
        name = input("Название рейса: ").strip().title()
        clas = input("Название класса: ")

        if name in airline:
            passagir[nameClient] = {'airline':name}
            total.append(airline[name][clas])
            airline[name]['newseats'] -= 1
            print(passagir)
            print('Осталось: ', airline[name]['newseats'])
    elif choice == '5':
        print(passagir) 
        name = input("Название рейса: ").strip().title()
        seat = input("Название класса: ")
        total.pop(airline[name][newseat])
        print(f"Отменен рейс: ', airline {name} {newseat}")
    else:
        print("Рейс не найден")    
