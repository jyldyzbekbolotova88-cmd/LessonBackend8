# цикл - повторение одного и того же действия
# for, while
#names = ['gena', 'одного', 'vanya', 'действия','gena']
# i - временная переменная внутри цикла, который мы сами указываем его название, оно может быть каким угодно, но кроме зарезервированных
#for i in names:
#    print()

#while - пока, ставим условие, While True
#n = 0
#while n<3:
#    print("Hello")
#    n=n+1

secret = {"gena":'Land',
          "Zhyldyz":'manas2112'
          }

while True:
    login= input("Введите логин: ")
    n=1
    while n < 4:
        password = input("Введите пароль: ") 
        if password ==secret[login]:      
            print("Успешный вход")
            break
        else:    
            print(f"Неверный пароль,  попыток{n} из 3(трех)")
            if n==3:
                print("Вернитесь через 5мин")
            n = n + 1
            continue
    else:
        print("Нет такого человека")

checkpassword()    
    