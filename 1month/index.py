# Переменные (var-variable) - коробка с именем , в которую мы можем присвоить какое то значение
# = присвоение
# регистр - нижний регистр(арорвыло) и верхний регистр(РОВАОВСТ)
# переменные регистры зависимы
# желтая ощибка - когда он (питон) что то не находит
# красная ошибка =критическая ошибка


# print () выводит все что внутри
# input () спрашивает
# int () переводит в целое (float, bool) str('456)
# float () числа с остатками, переводит в целое int, float
# str () строка 'Hello 1' "Hello 2" """Hello 3""", переводит сроку
# bool () - True-1, False-0
# type() проверяет и показывает какого типа объект
# len () считает сколько элементов в переменной




redblue1 = 5
print(redblue1)
redBlue2 = 8
print (redblue1)
redblue = 13
print(redblue)
redblue = 3
print(redBlue2+redblue)

name = "Zhyldyz"
prof = "Web Develeper"
print(name + prof)
# когда мы обьеденяем  строки через плюс - это назыветяся конкантенация ( склеивание строк)
print (name*2) #  к строкам из ариф опер. работает только *
print(len(prof))
# методы строк
print(prof.upper())
print(prof.lower())
prof = prof.capitalize
print(prof)
fullname = input ( "Введите свое ФИО:"). title()
# fullname = fullname.title()
print(fullname)

# индексы и срезы
# индексы - нумерация
myWork = 'I\'m Backend developer'
myWork = "Im Backend developer"
  #0123456789
print(myWork[11] + myWork[12] + myWork[13]+myWork[14]+ myWork[15] +myWork[16]+myWork[17]+myWork[18]+myWork[19])
print(myWork[3:14:2])
