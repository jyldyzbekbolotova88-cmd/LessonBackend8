# типы данных
#float 1.5 неизменяемые
#int 34 -106 неизменяемые
#bool True False неизменяемые
#str '' "" """"""неизменяемые
# list - списки[]- упорядоченный изменяемый тип данных

#names = ['Asinat', 'Aisu', 'Aisu','Umid','Aisu','Muhammed']
#names.append('Zhyldyz')
#print(names.count('Aisu'))
#names.insert(4, 'Nurai')
#names.remove('Aisu')
#names.pop(5)
#print(names.index('Umid'))
#names.reverse()
#print(names)

#######
#contact_names = ['Aisu','Vika','Gena']
#print("""
#        1-Добавлять новый контакт
#       2-Удалять контакт
#        3-изменить имя контакта
#         4-посмотреть все контакты
#         """)
#choice = int(input("Выберите действие:"))
#if choice ==1:
#    add_name = input("Введите имя:")
#    contact_names.append(add_name)
#    print(contact_names)
#elif choice == 2:
#    add_name = input("Удалить контакт:")
#    contact_names.remove(add_name)
#    print(contact_names)
#elif choice == 3:
#    rename = input("Введите имя для изменения:")
#    if rename in contact_names:
#        rem = contact_names.remove(rename)
#        add_name = input("Введите имя:")
#        contact_names.append(add_name)
#        print(contact_names)
#elif choice == 4:
#    print(contact_names) 
#else:
#    print("Введите от 1 го до 4")      
        
#########
contact_names = ['Aisu','Vika','Gena']
contact_phones = ['0700700700','0500700700','0200700700']
print("""
         1-Добавлять новый контакт
         2-Удалять контакт
         3-изменить имя контакта
         4-посмотреть все контакты
         """)
choice = int(input("Выберите действие:")) 
if choice == '1':
    add_name = input("Введите имя:")
    add_phones = input("Введите номер:")
    contact_names.append(add_name)
    contact_phones.append(add_phones)
    print(contact_names)
    print(contact_phones)
elif choice == '2':
    print(contact_names)
    print(contact_phones)
    delet_name = input("Удалить контакт:")
    add_phones = input("Удалить номер:")
    contact_names.remove(delet_name)
    contact_phones.remove(add_phones)
    print(contact_names)
    print(contact_phones)
elif choice == '3':
    print(contact_names)
    print(contact_phones)

    rename = input("Введите имя для изменения:")
    rephones = input("Введите номер для изменения:")

    if rename in contact_names:
        rem = contact_names.remove(rename)
        add_name = input("Введите имя:")
        contact_names.append(add_name)
        print(contact_names)
    
elif choice == '4':
    print(contact_names)
    print(contact_names) 
else:
    print("Введите от 1 го до 4")

