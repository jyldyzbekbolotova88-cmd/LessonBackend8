# циклы - то что повторяется раз за разом
# for - зависит от того по чему она проходится
# while - оно проходится до тех пор, пока мы не поставим когда остановится

# range(start:stop:step)- Генерация чисел от и до и шагов
for i in range(1,10):
    print(i, 'Hello')

contact_names = ['Aisu','Vika','Gena']  
for name in contact_names:
    print(name)  
# Задача
name = ['Aisu','nura','Vika','Gena', 'chopa', 'beka'] 
little = []
big = [] 
for na in name:
    if na.islower():
        little.append(na)
    else:
        big.append(na)
print(big)
print(little)

#########
movie = '124Fed45432rgrg454grrr'
bukvy = []
numbers = []
for a in movie:
    if a.isdigit():
        bukvy.append(a)
    else:
        numbers.append(a)
print(bukvy)
print(numbers)

#########
orders = ["koфе","Чай","Пирог","Капучино","Салат"]
print("""
  1.Показывает все заказы
  2. Считает, сколько заказов начинается с определенной буквы
  3. Проверяет, есть ли заказ с определенным словом(например кофе)
  4.Добавляет новый заказ, если он написан буквами, а не цифрами:
                 """)
print("1.Показывает все заказы")
print("2. Считает, сколько заказов начинается с определенной буквы")
print("3. Проверяет, есть ли заказ с определенным словом(например кофе)")
print("4.Добавляет новый заказ, если он написан буквами, а не цифрами")

choice = int(input("Выберите действие:"))
if choice == 1:
    orders = ["Koфе","Чай","Пирог","Капучино","Салат"]
if orders:
    for order in orders:
     print(order) 
elif choice == 2: 
    orders = ["Koфе","Чай","Пирог","Капучино","Салат"]    
    print(len(orders))
    choice = input("Введите букву:").count
    for letter in orders:
     if letter == 'K':
        count += 0
    print(f"Количество букв 'К':") 
    print(orders.count('К')) 

elif choice == 3:
    if "Кофе" in orders:
     print("есть")
elif choice == 4:
   new_order = input("Введите новое меню:") 
   orders.append(new_order.capitalize())
print(orders)        
    
    


