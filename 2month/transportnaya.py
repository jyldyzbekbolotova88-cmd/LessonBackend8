# Задача: Транспортная компания ведёт учёт грузов, которые нужно доставить.
# Каждый груз имеет: название груза, вес (в кг), город назначения ,стоимость доставки (в сомах), статус — “в пути” или “доставлен”
# 1)Показывает все грузы.
# 2)Добавляет новый груз.
# 3)Находит все грузы, направленные в указанный город.
# 4)Находит самый тяжёлый груз.
# 5)Показывает все грузы дешевле заданной стоимости.
# 6)Меняет статус груза на “доставлен”.
# 7)Увеличивает стоимость всех доставок на 10%.
# 0)Завершает работу программы.
cargo_list =[
    {"название": "Телевизор", "вес": 15, "город": "Ош", "стоимость": 1200, "статус": "в пути"},
    {"название": "Холодильник", "вес": 45, "город": "Бишкек", "стоимость": 3000, "статус": "в пути"},
    {"название": "Книги", "вес": 5, "город": "Талас", "стоимость": 500, "статус": "доставлен"},
    {"название": "Мебель", "вес": 70, "город": "Баткен", "стоимость": 5000, "статус": "в пути"},
]

def  ViewAlllist():
    for list in cargo_list:
        print(list["название"], list["вес"], list["город"], list["стоимость"],list["статус"])
def newlist():
    name = input("Введите название груза: ")
    wet = int(input("Введите вес: "))
    town = input("Введите город: ")
    price = input("Введите цену: ")
    status = input("Введите статус: ")
    cargo_list.append({"название": name, "вес": wet, "город":town, "стоимость": price,"статус": status})
    ViewAlllist() 
def searchTown():
    gor = input("Введите город для поиска (Ош/Бишкек/Талас/Баткен: )")
    # found = [p for p in cargo_list if p['город'] == town] тернарный оператор
    found = []
    for p in cargo_list:
        if p['город'] == gor:
            found.append(p)
    if found:
        print(f"Груз в город {gor}:")
        for p in found:
            print(p["название"], p["вес"], p["город"], p["стоимость"],p["статус"])
    else:
        print(f"нет такого города {gor}")
def searchMaxWet():
    limit = int(input("Введите максимальный вес для фильтрации: "))
    filtered = [p for p in cargo_list if p['вес'] >= limit]
    if filtered:
        print("Тежелее груз: ")
        for p in filtered:
            print(p["название"], p["вес"], p["город"], p["стоимость"],p["статус"])
    else:
        print(f"нет тяжелее груза   {limit} ") 
def  searchMinPrice():
    limit = int(input("Введите минимальную цену для фильтрации: "))
    filtered = [p for p in cargo_list if p['стоимость'] <= limit]
    if filtered:
        print("Товары дешевле: ")
        for p in filtered:
            print(p["название"], p["вес"], p["город"], p["стоимость"],p["статус"])
    else:
        print(f"нет груза ниже {limit} стоимости") 
def changeStatus():
    cargo_name = input("Введите груз: ")
    new_status = input("Введите статус: ") 
    found = False
    for cargo in cargo_list:
        if cargo['название'] == cargo_name:
            cargo['статус'] = new_status
            found = True
            break  
    if found:
        print(f"Статус груза '{cargo_name}' обновлен до '{new_status}'.")
    else:
        print(f"Груз с названием '{cargo_name}' не найден.")


print(cargo_list)
def upPriceAllPercent():
    for item in cargo_list:
        item["стоимость"] = int(item["стоимость"] * 1.1)
        print(cargo_list)

    




while True:
    print("""
# 1)Показывает все грузы.
# 2)Добавляет новый груз.
# 3)Находит все грузы, направленные в указанный город.
# 4)Находит самый тяжёлый груз.
# 5)Показывает все грузы дешевле заданной стоимости.
# 6)Меняет статус груза на “доставлен”.
# 7)Увеличивает стоимость всех доставок на 10%
# 0)Завершает работу программы         
# """)

    
       


    choice = input("Выберите действие: ")
    if choice == '1':
        ViewAlllist()
    elif choice == '2':
        newlist()
    elif choice == '3':
        searchTown()
    elif choice == '4':
        searchMaxWet()
    elif choice == '5':
        searchMinPrice()
    elif choice == '6':
        changeStatus()    
    elif choice == '7':
        upPriceAllPercent()
    elif choice == '0':
        break