#name = input("Введите имя: ")
#age = input("Введите возраст: ")
#score = input("Введите балл: ")
#subject = input("Введите любимый предмет: ")
#info = {}
#info['имя'] = name
#info['возраст'] = age
#info['балл'] = score
#info['любимый предмет'] = subject
#print(info)

############
#name = input("Введите имя: ")
#dict =  {"Zhyldyz":name }
#del dict[name]
#print(dict)

#########
name = input("name:")
age = int(input("age:"))
prof = input("prof:")
dict = {
    'name': name,
    'age': age,
    'prof': prof
}
print(dict)

########
name = input("name:")
print(name)

########
name = input("Введите имя: ")
newname = input("Новое имя:")
print(newname)
score = input("Введите балл: ")
newscore = input("Новый балл:")
print(newscore)

#####
sezon = int(input("Введите номер месяца:"))
if sezon in (12,1,2):
    print('Зима')
elif sezon in (3,4,5):
    print('Весна') 
elif sezon in (6,7,8):
    print('Лето')    
elif sezon in (9,10,11):
    print('Осень')
else:
    print("Введите от 1го до 12ти")

    #########
n1 = 33
n2 = 43
n3 = 54
if n1 > 10 and n2 > 10 and n3 > 10:
    print ("yes")
elif    n1 < 10 and n2 < 10 and n3 < 10:
    print ("no")  

######
a = 1
b = 3
c = 4

a = int(input("Введите первое число: ")) 
b = int(input("Введите второе число: "))   
c = int(input("Введите третье число: "))
print((a > 0) + (b > 0) + (c > 0))
    #########


years =int(input("Введите количество лет:"))
month = int(input("Введите количество месяцев:"))
mon = 29
total_days = (years*12+month)*mon
print("Общее количество дней",total_days)


############## №8
#a = int(input('Введите число:'))
#if a % 3 == 0 and a % 5 == 0:
#    print("ого, делится")
#elif a % 3 == 0:
#    print("арара")
#elif a % 5 == 0:
#    print("огого") 
#else:
#     print("Число не соответствует условиям.") 

######## №9
#age = int(input("Ваш возраст:"))
#if age < 16 and age >0:
#    print("еще рано")
#elif age >= 18 and age <40:
#    print("идем служить")  
#elif age >= 40 and age <100:
#    print("уже не надо")      
#else:
#    print("Пиши нормальный возраст!")

######## №11

n = int(input("Введите число:"))
if n > 0:
    print("Положительное")
elif n < 0:
    print("Отрицательное")
elif n == 0:
    print("Ноль")   


    ######### №12
a = int(input("Оценка:"))
a == '1', '2'
a == '3'
a == '4'
a == '5'
a >=  6
if a == 5:
    print("Отлично")
elif a == 4:
    print("Хорошо") 
elif a == 3:
    print("Удовлетворительно")
elif a in [1,2]:
    print("Плохо")
else:
   print("Не правильно ввели") 

   ######### №13
n1 = int(input("Введите первое число:"))
n2 = int(input("Введите второе число:"))
if n1 >n2:
    print("Первое число больше второго")
elif n1 < n2:
    print("Второе число больше первого")
else:
    print("Равны") 

############# №14
Parol = input("Введите пароль:")
if Parol == "admin123":
    print ("Доступ разрешён")
else:
    print("Доступ запрещён") 

###### №15
p = input("Введите пароль:")  
if  len(p) >= 8:
    print("Пароль верный")
elif len(p) < 8:
    print("Введите правильно (8 символов или более)")    

###### №16
s = int(input("ввести сумму:"))
print(s*87)
######## №17
word1 = input("Введите первое слово:")
word2 = input("Введите второе слово:")
if word1 == word2:
    print("Совпадают")
else:
    print("Разные") 

######## №18  
num1 = int(input("Введите первое число:")) 
num2 = int(input("Введите второе число:"))  
sym = input("Символ + - * /:")
if sym =='+':
    print(num1+num2)
elif sym == '-':
    print(num1-num2)
elif sym == '*':
    print(num1*num2)
elif sym == '/':
    print(num1/num2) 
else:
    print("Неверный ввод")               



