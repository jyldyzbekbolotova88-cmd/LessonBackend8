# ООП - объектно - орьентированное программирование 
# Наследование
# Инкапсуляция
    #public - публичный
    #protected -защищенный
    #private - приватный
# Полиморфизм
class Animal:
    def __init__(self,name,age,color): # конструктор класса
        self.name = name # атрибут класса
        self.age = age # атрибут класса
        self.color=color # атрибут класса

    def info(self):
        print(f"Имя {self.name} Возраст:{self.age} Цвет:{self.color}")
class Cat(Animal): #дочерний класс
    def mau(self):
        print("мяу-мяу")

class Dog(Animal): #дочерний класс
    def gav(self):
        print("гав-гав")

cat1 = Cat('Felix',3,'черная') #экземпляр класса
cat1.info()
dog1 = Dog('Bobik',2,'белая')  #экземпляр класса
dog1.info() 
cat1.mau()
dog1.gav()         

# Инкапсуляция
class Animal:
    def __init__(self,name,age,color): # конструктор класса
        self.name = name # атрибут класса
        self.__age = age # атрибут класса
        self.color=color # атрибут класса
    @property # декоратор
    def age(self):
        return self.__age
    
    @age.setter
    def age(self,new_age):
        if new_age>0 and new_age <20:
            self.age = new_age

    def info(self):
        print(f"Имя {self.name} Возраст:{self.__age} Цвет:{self.color}")
class Cat(Animal): #дочерний класс
    def mau(self):
        print("мяу-мяу")

class Dog(Animal): #дочерний класс
    def gav(self):
        print("гав-гав")

cat1 = Cat('Felix',3,'черная') #экземпляр класса
dog1 = Dog('Bobik',2,'белая')  #экземпляр класса
      