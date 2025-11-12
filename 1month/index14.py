#Функции:

#()- вызывают, из-за этого они работают
    # 1- встроенные функии:
        #print() input() type() list() len() т.п.
    # 2 - пользовательские функции - те функции что мы создаем
        # def, lambda
# функции - это блок кода
# def - имя которая объявляет функцию
def helloName(): # функция без аргумента
    print("Hello")

helloName()

def helloName2(name): # функция аргумента
    print("Hello", name)

helloName2('Никита')
######
def calculator():
    while True:
        try:
            num1 = float(input("Первое: "))
        except ValueError:
            print("Пишите только числа")
            continue
        simbol = input("Введите символ: ")
        try:
            num2 = float(input("Второе: "))
        except ValueError:
            print("Пишите только числа")
            continue  
        if simbol =='+':
            print(num1+num2)
        elif simbol =='-':
            print(num1-num2) 
        elif simbol =='*':
            print(num1*num2)
        elif simbol =='/':
            print(num1/num2)
        else:
            print("Введите один из них: + - * /")
calculator()
         