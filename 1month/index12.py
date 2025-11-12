# Работа с файлами
# расширение .txt, .docs, .py, .mp3, .mp4, .jpg, .jpeg, .png,
#mode - режимы
# r - read -чтение
# w - write - писать - создание нового файла, старый очищает
# a - append- добавлять, без изменений старого
# x - создание нового файла, но если есть такая то вызов ошибка
# b - binary - используется при работе с изображением и т.п объектами вместе с rb и wb
# t - текстовый режим по умолчание
# open() функция во круг которого все крутится
# кодировка - utf-8 то читает и отображает корректно кириллицу и латиницу, as- как
#with open('students.txt', 'w', encoding='utf-8') as file:
 #   file.write('Сегодня отличная погода\n')
 #   file.write('На урок пришли 12 человек')
 #  file.close()
while True:
    fullname = input("ФИО:")
    age = int(input("Ваш возраст: "))
    if age < 18 and age >0:
        with open('zapas.txt', 'a', encoding='utf-8') as file:
            file.write(f"{fullname},{age}\n")
            file.close() 
    elif age >= 18 and age < 45:
        with open('goden.txt', 'a', encoding='utf-8') as file:
            file.write(f"{fullname},{age}\n")
            file.close()
    elif age >= 45 and age < 100:
        with open('penciya.txt', 'a', encoding='utf-8') as file:
            file.write(f"{fullname},{age}\n")
            file.close()               
    else:
        print("Неправильный возраст")