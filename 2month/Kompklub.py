# Задача Симуляция компьютерного клуба
# создаём систему для комп клуба, где можно бронировать и оплачивать места.
# Каждый компьютер имеет свою цену за час, статус (свободен/занят), и время, когда его забронировали.
# Клиенты могут садиться за компьютер, играть и оплачивать время.
# Владелец клуба может смотреть выручку и управлять компьютерами.

class Computer:
    def __init__(self,comp_id,hourly_rate):
        self._id = comp_id # номер компа
        self.__hourly_rate  = hourly_rate #цена за час
        self._is_busy = False # false- свободен, True- занят
        self._current_client = None #занят ли комп
        self._hours = 0 # время начало сессии
        self._start_time = None

    @property
    def id(self):
        return self.__id
    
    
    @property
    def hourly_rate(self):
        return self.__hourly_rate
    
    @hourly_rate.setter
    def hourly_rate(self, amount):
        if amount>=50:
            self.__hourly_rate = amount 
        else:
            print("Ошибка, за час не меньше 50с") 
            self.__hourly_rate(50)         

    def start_session(self, client, hours):
        if self._is_busy:
            self._current_client = client
            self._start_time = datetime.datetime.now()
            self._is_busy = True
            print(f"Сессия для клиента {client.name} на компьютере {self.__id} началась на {hours} часов.")
            return True
        else:
            print(f"Компьютер {self.__id} уже занят.")
            return False

    def end_session():
        pass
    def info():
        pass
    

class Client:
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance  
    
    def pay(amount):
        pass 

    def add_balance(amount):
        pass

    def info():
        pass

class Club:
    def __init__(self,name, computers):
        self._income = True
    
    def add_computer(computer):
        pass 
    
    def find_free_computer():
        pass

    def serve_client(client, hours):
        pass 

    def end_all_sessions():
        pass

    def show_status():
        pass


        


# Свойства:
# hourly_rate — с @property и @setter: цена не может быть ниже 50 сом.
# id — только для чтения (@property, без setter).



