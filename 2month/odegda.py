products = [
    {"название": "Футболка", "цена": 800, "размер": "M", "категория": "мужская"},
    {"название": "Платье", "цена": 1500, "размер": "L", "категория": "женская"},
    {"название": "Куртка", "цена": 3500, "размер": "XL", "категория": "мужская"},
    {"название": "Шорты", "цена": 1200, "размер": "S", "категория": "детская"},
    {"название": "Джинсы", "цена": 2200, "размер": "L", "категория": "мужская"},
]
def ViewAllProducts():
    for prod in products:
        print(prod["название"], prod["цена"], prod["размер"], prod["категория"])

def newProduct():
    name = input("Введите название одежды: ")
    price = int(input("Введите цену: "))
    size = input("Введите размер одежды: ")
    category = input("Введите категорию одежды: ")
    products.append({"название": name, "цена": price, "размер":size, "категория": category})
    ViewAllProducts()
   
def searchCategory():
    cat = input("Введите категорию для поиска (мужская/женская/детская)")
    # found = [p for p in products if p['категория'] == cat] тернарный оператор
    found = []
    for p in products:
        if p['категория'] == cat:
            found.append(p)
    if found:
        print(f"Товары категории {cat}:")
        for p in found:
            print(p['название'], p["цена"], p["размер"], p["категория"])
    else:
        print(f"нет товара такой категории {cat}")

def searchMaxPrice():
    limit = int(input("Введите максимальную цену для фильтрации: "))
    filtered = [p for p in products if p['цена'] >= limit]
    if filtered:
        print("Товары дороже: ")
        for p in filtered:
            print(p['название'], p["цена"], p["размер"], p["категория"])
    else:
        print(f"нет товара выше {limit} цены")
def searchMinPrice():
    limit = int(input("Введите минимальную цену для фильтрации: "))
    filtered = [p for p in products if p['цена'] <= limit]
    if filtered:
        print("Товары дешевле: ")
        for p in filtered:
            print(p['название'], p["цена"], p["размер"], p["категория"])
    else:
        print(f"нет товара ниже {limit} цены")

def upPriceAllPercent():
    for item in products:
        item["цена"] = int(item["цена"] * 1.05)
        print(products)



while True:
    print("""
    1. Показать все товары
    2. Добавить новый товар
    3. Найти товары по категории
    4. Найти самый дорогой товар
    5. Отфильтровать товары дешевле заданной цены
    6. Поднять цену всем товарам на 5%
    7. Выйти из программы""")
    choice = input("Выберите действие: ")
    if choice == '1':
        ViewAllProducts()
    elif choice == '2':
        newProduct()
    elif choice == '3':
        searchCategory()
    elif choice == '4':
        searchMaxPrice()
    elif choice == '5':
        searchMinPrice()
    elif choice == '6':
        upPriceAllPercent()
    elif choice == '7':
        break