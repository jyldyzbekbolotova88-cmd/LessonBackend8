books = {
"451° по Фаренгейту": {"author": "Рэй Брэдбери", "year": 1953, "available": True},
"Преступление и наказание": {"author": "Ф. Достоевский", "year": 1866, "available": False},
}
while True:
    print("""
    Добавить новую книгу (название, автор, год, доступность).
    Удалить книгу по названию.
    Показать все книги красиво, построчно.
    Изменить данные книги (год, автора или доступность).
    Найти книгу по названию и вывести её данные.
    Завершить программу""")
    choice = input("Выберите действие:")
    if choice == '1':
        book = input("Книга:").title().strip()
        if len(book)>30:
            print("Имя должно быть не больше 30 символов")
            continue
        if len(book)<3:
            print("Имя больше 3х символов")
            continue
        try:
            year = int(input("Год:"))
        except ValueError:
            print("Пишите только числа")
            continue
        author = input("Автор:")
        available = input("Доступность:")
        books[book] = {"Название книги":book, "author": author, "year": year, "available":available }
        print(f"Книга добавлен {book} в наш список")
    elif choice == '2':
        name = input("Удалить книгу:").title().strip()
        if name in books:
            del books[name]
            print(books)
        else:
            print("Нет такой книги")    
    elif choice == '3':
        for book,data in books.items():
            print(f"Книга:{book}/Автор:{data['author']}\  Год выпуска:{data['year']} / Доступность :{data['available']}") 
    elif choice == '4':
            option = input("поменять 1-год,2-автор,3-доступность:") 
            if option == '1':
                books[name]['year'] = int(input("Введите год:"))
            elif option == '2':
                books[name]['автор'] = input("Напишите автора:")
            elif option == '3':
                books[name]['доступность'] = input("Изменить доступность:")
            else:
                print("Нет такой имени") 
    elif choice == '5':
            break              

    


        