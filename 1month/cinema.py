cinema = {
    "Дюна 2": {"seats": 5, "price": 350},
    "Бэтмен": {"seats": 1, "price": 400},
    "Опенгеймер": {"seats": 4, "price": 450},
}
client = {} # здесь будут люди что купили билет на фильм
total = []
while True:
    print("""
    1. Показать все фильмы
    2. Добавить новый фильм
    3. Удалить фильм
    4. Купить билет
    5. Показать выручку кинотеатра
    6. Изменить цену или количество мест
    7. Выйти из программы""")
    choice = input("Выберите действие: ")
    if choice == '1':
        for name, data in cinema.items():
            print(f"{name} | Мест: {data['seats']}шт. Цена: {data['price']}сом")
    elif choice == '2':
        name = input("Название фильма: ").strip().title()
        if name in cinema:
            print("Такой фильм есть")
            continue
        else:
            seat = int(input("Кол-во мест: "))
            price = int(input("Цена: "))
            cinema[name]={'seats':seat, 'price':price}
            print(f"Успешно добавлено {name}")
    elif choice == '3':
        name = input("Название фильма: ").strip().title()
        if name in cinema:
            del cinema[name]
            print(f"Успешно удалено {name}")
        else:
            print("Нет такого фильма")
    elif choice == '4':
        nameClient = input("Ваше имя: ")
        name = input("Название фильма: ").strip().title()
        if name in cinema:
            client[nameClient] = {'movie':name}
            if cinema[name]['seats'] <=0:
                print("Нет мест")
                continue
            total.append(cinema[name]['price'])
            cinema[name]['seats'] -= 1
            print(client)
            print('Осталось: ', cinema[name]['seats'])
    elif choice == '5':
        print('Общая выручка: ', sum(total))
    elif choice == '6':
        newcinema = input("Фильм:")
        newseats = int(input("Место: "))
        cinema['seats'] = newseats
        newprice = input("Цена:")
        cinema['price'] = newprice
        print(f"{newcinema}, |Новое место: {newseats}/новая цена: {newprice}")
    elif choice == '7':
        break    
    else:
        print("Правильно введите действие")    




    



        
           
    
        
            

                           
