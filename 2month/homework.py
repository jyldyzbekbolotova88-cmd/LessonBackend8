tarif = {
    '3 часа': 150,
    '5 часа': 220,
    '7 часа': 330,
}
clients = {
    "Agent007": {'password':'qwerty','balance':300, }
}
def register():
    login = input("Введите логин: ").strip()
    password = input("Введите пароль: ").strip()
    clients[login] = {'password':password, 'balance':0}
    print(f"Поздравляем {login}, теперь вы наш игрок")

def login():
    login = input("Введите логин: ").strip()
    for i in clients:
        if i == login:
            password = input("Введите пароль: ").strip()
            if clients[login]['password'] == password:
                print("Да вы реально местный")
            else:
                print("пароль неверный")
                continue
        else:
            print("Вы не местный")

def viewBalance():
    login = input("Введите логин: ").strip()
    for i in clients:
        if i == login:
            password = input("Введите пароль: ").strip()
            if clients[login]['password'] == password:
                print('У вас на счете:',clients[login]['balance'],'сом')

def addBalance():
    login = input("Введите логин: ").strip()
    new_balance = int(input("Введите сумму: "))
    if login in clients:
        if new_balance > 0 and new_balance <= 10000:
            print("За раз можно пополнять от 1 до 10 тысяч сом")
            clients[login]['balance'] += new_balance
            print("Успешно пополнено{new_balance} сом теперь у вас {clients[login]['balance']} сом ")
        else:
            print("Пишите корректную сумму")
    else:
        print("Нет такого логина")        

def buyTarif(login):
    if login in clients:
        for name,price in tarif.items():
            print('-------НАШИ ТАРИФЫ-------') 
            print(f"{name}: {price} сом")
        choice_tarif = input("3 часа\n5 часа\n7 часа\nКакой тариф хотите?").strip().lower()
        if tarif[choice_tarif]>clients[login]['balance']:
            print("У вас не хватает денег")
            addBalance()
        else:
            clients[login]['balance']-= tarif[choice_tarif]  
            print("Успешная покупка")
            print("На балансе",clients[login]['balance'])               


    
    


while True:
    print("1-Регистрация\n2-Логин\n3-Посмотреть баланс аккаунта\n4-Пополнить баланс\n5-купить тариф")
    choice = input("Выберите действие: ")
    if choice == '1':
        register()
    elif choice == '2':
        login()
        continue
    elif choice == '3':
        viewBalance()
    elif choice == '4':
        addBalance()
    elif choice == '5':
        login = input("Введите логин: ").strip()
        buyTarif(login)
    elif choice == '0':
        print("Спасибо что зашли")
        break        

    