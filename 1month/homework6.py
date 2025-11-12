# Создай консольную программу, которая управляет бронированием авиарейсов.

# У компании есть список рейсов, у каждого — количество мест в экономе и бизнес-классе, цена, а также число проданных билетов.

# Пользователи могут просматривать рейсы, добавлять, изменять, удалять, искать, покупать билеты, отменять покупку и смотреть статистику.
airline = {
    "Бишкек - Дубай": {"econom": 4, "business": 2, "price_econom": 15000, "price_business": 30000, "продано": 0},
    "Ош - Москва": {"econom": 3, "business": 1, "price_econom": 12000, "price_business": 25000, "продано": 0},
}

total = []
while True:
    print("""
1. рейсы
2. добавлять
3. изменять
4. удалять
5. искать
6. покупать билеты
7. отменять покупку
8. смотреть статистику
    """)
    choice = input("Выберите действие: ")
    if choice == '1':
        for name,data in airline.items():
            print(f"Рейс:{name} | Эконом: {data["econom"]} места. Цена: {data["price_econom"]}сом \n.| Бизнес класс: {data["business"]} места. Цена: {data["price_business"]}сом")
    elif choice == "2":
        air = input("Название рейса: ").title().strip()
        if air in airline:
            print("Такой рейс уже есть")
            continue
        econom = (input("Кол эконом мест: "))
        if len(econom) > 0 and len(econom) <= 50:
            price_econom = int(input("Введите цену билет: "))
        else:
            print("Кол мест мах 50")
            continue
        business = (input("Кол Бизнес мест: "))
        if len(econom) > 0 and len(econom) <= 8:
            price_business = int(input("Введите цену билет: "))
        else:
            print("Кол мест мах 8")
            continue
        airline[air] = {"econom":econom, "price_econom":price_econom, "business":business, "price_business":price_business,}
        print(f"Рейс:{air} Добавлен")
    elif choice == "3":
        air = input("Названия рейса: ").title().strip()
        if air in airline:
            print("1. Эконом мест\n2. Эконом цена\n3. Бизнес мест\n4. Бизнес цена")
            var = input("Изменить: ")
            if var == "1":
                airline[air]["econom"] = int(input("Кол мест: "))
                print("Кол мест успешно изменен")
            elif var == "2":
                airline[air]["price_econom"] = int(input("Цена: "))
                print("Цена успешно изменен")
            elif var == "2":
                airline[air]["business"] = int(input("Кол мест: "))
                print("Кол мест успешно изменен")
            elif var == "2":
                airline[air]["price_business"] = int(input("Цена: "))
                print("Цена успешно изменен")
            else:
                print("Выберите только эти варианты")
                continue
        else:
            print("Нет такого рейса")
            continue
    elif choice == "4":
        air = input("Введите названия рейса: ")
        del airline[air]
        for name,data in airline.items():
            print(f"Рейс:{name} | Эканом: {data["econom"]} места. Цена: {data["price_econom"]}сом \n| Бизнест класс: {data["business"]} места. Цена: {data["price_business"]}сом")
    elif choice == "5":
        air = input("Введите названия рейса: ")
        if air in airline:
            for name,data in airline.items():
                print(f"Рейс:{air} | Эконом: {data["econom"]} места. Цена: {data["price_econom"]}сом \n| Бизнес класст: {data["business"]} места. Цена: {data["price_business"]}сом")
        else:
            print("Нет такого рейса")
            continue
    elif choice == "6":
        air = input("Введите названия рейса: ")
        if air in airline:
            choice = input("Выберите класс 1-Эконом | 2-Бизнес: ")
            if choice == "1":
                for air in airline:
                    client = int(input(f"Рейс: {air} Стоимость: {airline[air]["price_econom"]}: "))
                    if client == airline[air]["price_econom"]:
                        airline[air]["econom"] -= 1
                        airline[air]["продано"] += 1
                        total.append(airline[air]["client"])
                        print("Билет успешно куплен")
                    else:
                        print("Не верный сумма")
                    break
            elif choice == "2":
                for air in airline:
                    client = int(input(f"Рейс: {air} Стоит: {airline[air]["price_business"]}: "))
                    if client == airline[air]["price_business"]:
                        airline[air]["business"] -= 1
                        airline[air]["продано"] += 1
                        total.append(f"airline{air},[client]")
                        print("Билет успешно куплен")
                    else:
                        print("Не верный сумма")
                    break
            else:
                print("Выберите один из двух классов")   
        else:
            print("Нет такого рейса")
    elif choice == "7":
        air = input("Введите названия рейса: ")
        if air in airline:
            choice = input("Выберите класс 1-Эконом | 2-Бизнес: ")
            if choice == "1":
                airline[air]["econom"] += 1
                airline[air]["продано"] -= 1
                total.pop(f"airline{air},[client]")
                print("Билет успешно отменен")
            elif choice == "2":
                airline[air]["econom"] += 1
                airline[air]["продано"] -= 1
                total.pop(f"airline{air},[client]")
                print("Билет успешно отменен")
            else:
                print("Выберите один из двух классов") 
        else:
            print("Нет такого рейса")
    elif choice == "8":
        print('Общая выручка: ', sum(total))