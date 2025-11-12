# input()все что мы пишем в него, будет типом данных str

# ASCII table
print(-4>-5)
print('A'>'#')
print('^'==')')
print('f'<'L')
print('+'>'-')

# Условные конструкции
# if - если
# elif = else if - иначе если
# табуляция - 4 пробела
# pass - пропуск (заглушка для кода чтобы она не вызывала Error)
num1 = 1.2
num2 = True
if num2 > num1:
    print("я num2 крутой")
elif  num1 > num2:
    print("я num1 ваще крут")
else:
    print("я не знаю")    


number1 = int(input("Первое число:"))
symbol = input ("Символ = - * /")
number2 = int (input("Второе число:"))
if symbol == '+':
    print(number1+number2)
elif symbol == '-':
    print(number1-number2)
elif symbol == '*':
    print(number1*number2)  
elif symbol == '/':
    print(number1/number2)    
else:
    print("Пишите правильно!")   
    
S = "   hello  world!  "
S.islower()
    