# Функции
# () вызывают, из-за этого они работают
    # 1- встроенные функции:
        # print() input() type() list() len() и т.п.
    # 2- пользовательский функции- те функции что мы создаем 
        # def, lambda
# def - имя которе объявляет функцию
def helloName():
    print("Hello")

#helloName()

def helloName2(name): # функция без аргументов
    print("Hello")

#helloName2('Никита')


def calculator():
    while True:
        try:
            num1 = float(input("Первое: "))
        except ValueError:
            print("Пишите только числа")
            continue
        simbol = input("символ: ")
        try:
            num2 = float(input("Второе: "))
        except ValueError:
            print("Пишите только числа")
            continue
        if simbol == '+':
            print(num1+num2)
        elif simbol == '-':
            print(num1-num2)
        elif simbol == '*':
            print(num1*num2)
        elif simbol == '/':
            print(num1/num2) 
        else:
            print              
#calculator() 

def numrevers(negativeNum):
    negativeNum = negativeNum*-1
    print('Она теперь:',negativeNum) 
#numrevers(-20)

    