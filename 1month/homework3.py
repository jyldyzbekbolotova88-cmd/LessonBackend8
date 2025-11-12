orders = ["koфе","Чай","Пирог","Капучино","Салат"]
print("""
  1.Показывает все заказы
  2. Считает, сколько заказов начинается с определенной буквы
  3. Проверяет, есть ли заказ с определенным словом(например кофе)
  4.Добавляет новый заказ, если он написан буквами, а не цифрами:
                 """)
choice = int(input("Выберите действие:"))
if choice == 1:
    for i in orders:
        print(i, end=', ')
elif choice == 2: 
    letter = input("Напишите букву: ").title()   
    count = 0
    for i in orders:
        if letter in i.title():
            count += 1
    print(count)       
elif choice == 3:
    order = input("Напишите слово: ").title()
    if order in orders:
        print(order)  
elif choice == 4:
    add = input("Добвьте заказ: ").title()
    orders.append(add)
    print("Успешно добавлено")
    print(orders)
   













