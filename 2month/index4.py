class Car: # Создание класса
    def __init__(self, brand,model): # Конструктор класса
        self.brand = brand # атрибуты класса
        self.model = model
        self.speed = 0
        self.is_going = False # состояние едет/не едет
    def start(self, new_speed):
        self.speed += new_speed
        self.is_going = True
    def stop(self):
        self.speed = 0
        self.is_going = False
    def rename(self, new_brand, new_model):
        self.brand= new_brand
        self.model = new_model
    def info(self):
        return f"{self.brand} {self.model} скорость: {self.speed} Машина: {'едет' if self.is_going else 'не едет'}"
    
    katya = ('kia', 'k5')
    katya.start(50)
    katya.stop()
    katya.rename('BMW','X7')
    print(katya())