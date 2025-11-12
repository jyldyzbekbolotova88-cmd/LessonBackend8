#Каждый тур имеет свою цену, длительность, статус (доступен/#забронирован) и клиента, который его купил.
#Клиенты могут просматривать доступные туры, бронировать и #оплачивать их.
#Агентство может смотреть общую выручку и управлять турами.

class Tour:
    def __init__(self, id, price,days):
        self.__id = id # уникальный номер тура (инкапсулированный, доступ только через свойство);
        self.__price = price # цена тура (инкапсулированный,        управляется через @property);
        self._is_booked = False # True-занят/False-свободен 
        self._client = None
        self._days = days   # количество дней тура.  
    @property
    def id(self):
        return self.__id
    @property
    def price(self):
        return self.__price
    @price.setter
    def price(self, newPrice):
        if newPrice >= 5000 and newPrice <=100000:
            self.__price = newPrice
        else:
            print("Цена должна быть выше 5000с")    

    
    def book(self,client):   
        if self._is_booked:
            print("Тур забронирован")
            self._client = client
            print(f"Тур {self.__id} успешно забронирован клиентом {client.name}.")
            return True
        else:
            print(f"Недостаточно средств на балансе клиента {client.name} для бронирования тура {self.__id}.")
            
    def cancel_booking(self):  # отменяет бронь, делает тур доступным
        if self._is_booked:
            self._client_name = self._client.name
            self._is_booked = False
            self._client = None
            print(f"Бронь тура {self.__id} отменена. Тур снова доступен.")
        else:
            print(f"Тур {self.__id} не был забронирован.")

    def info(self):       #краткая информация о туре.
        status = 'Забронирован' if self._is_booked else "Доступен"
        client_info = f" Клиент: {self._client.name}" if self._client else '-'
        return (f"Тур ID: {self.__id}, Цена: {self.__price} сом, Длительность: {self._days} дней, "
                f"Статус: {status}{client_info}")




class Client:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance


    def pay(self,amount):  #уменьшает баланс, если хватает денег;
        if self.balance >= amount:
            self.balance -= amount
            return True
        return False 
    
    def add_balance(self,amount): #пополнение счёта;
        if amount > 5000:
            self.balance += amount
            print(f"Баланс клиента {self.name} пополнен на {amount} сом. Текущий баланс: {self.balance} сом.")
            
    def info(self): #возвращает строку с именем и балансом.
        return f"Имя: {self.name}, Баланс: {self.balance} сом"

class Agency:
    def __init__(self, name):
        self.name = name
        self.tours = []
        self._income = 0     #защищённый атрибут (доход агентства).

    def add_tour(self,tour):  #добавляет новый тур;
        print(f"\n--- Доступные туры в агентстве {self.name} ---")
        self.tours.append(tour)
    
    def show_available_tours(self): #показывает все свободные туры;
        print(f"\n--- Доступные туры в агентстве {self.name} ---")
        found = False
        for tour in self.tours:
            if not tour._is_booked:
                print(tour.info())
            found = True
        if not found:
            print("Нет доступных туров.")
    
    def book_tour(self,client, tour_id):  #бронирует тур для клиента;
        for tour in self.tours:
            if tour.id == tour_id:
                if tour.book(client):
                    self._income += tour.price
                return
        print(f"Ошибка: Тур ID {tour_id} не найден.")            
        
    def cancel_all_bookings(self): #отменяет все активные брони;
        print("\n--- Отмена всех бронирований ---")
        for tour in self.tours:
            if tour._is_booked:
                tour.cancel_all_bookings()

    def show_status(self): #показывает состояние всех туров    текущую    выручку.
        print(f"\n--- Статус агентства {self.name} ---")
        for tour in self.tours:
            print(tour.info())
        print(f"Общая выручка агентства: {self._income} сом.")

client1 = Client("Петя", 50000)
client2 = Client("Ваня")
client2.add_balance(20000)
tour1 = Tour(id=101, price=10000, days=7)
tour2 = Tour(id=102, price=6000, days=3)
tour3 = Tour(id=103, price=25000, days=14)
agency = Agency("Выгодные Туры")
agency.add_tour(tour1)
agency.add_tour(tour2)
agency.add_tour(tour3)
agency.show_available_tours()
agency.book("Петя")