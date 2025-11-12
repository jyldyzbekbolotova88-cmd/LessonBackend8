words = {
    'apple': 'яблоко',
    'phone': 'телефон'
}
def word_add_to_words():
    word_en = input("Введите слово на en:")
    word_ru = input("Введите слово на ru:")
    words[word_en]= word_ru
    print(f'Добавлено: {word_en}-{words[word_en]}')

def eng_to_rus():
    word_en = input("Введите англ слово:")
    if word_en in words:
        print(f'{word_en}-{words[word_en]}')
    else:
        word_add_to_words()
def  view_all_words():
    print([words])
def del_word():
    word = input("Введите слово для удаления: ")
    if word in words:
        del words[word]
        print(words)


while True:
    print("""
          1-перевод
          2-новое слово
          3-показать все слова
          4-удалить слова
          5-выйти""")       
    choice = input("Выберите действие:")
    if choice== '1':
        eng_to_rus()
    elif choice == '2':
        word_add_to_words()     
    elif choice == '3':
        view_all_words()    
    elif choice == '4':
        del_word()
    elif choice == '5':
        break        