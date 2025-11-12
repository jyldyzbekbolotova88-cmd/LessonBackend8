class Book:
    def __init__(self,title,author,year): # конструктор класса
        self.title = title # атрибут класса
        self.author = author # атрибут класса
        self.year=year # атрибут класса
        self.is_avialble = True
    def info(self):
        print(f"""Название {self.title} Автор:{self.author} Год:{self.year}, в  наличии {'есть'if self.is_avialble==True else'нету'}""") 
    def borrow(self):
        if  self.is_avialble:
            self.is_avialble= False
    def return_book(self):
        if   self.is_avialble== False:
            self.is_avialble= True 
    def title(self,new_title):
            self.title = new_title
    def author(self,new_author):
            self.author = new_author       


b = Book("Война и мир","Лев Толстой",1969)
b.borrow() 
b.info()    
b.return_book()  
b.info() 
b.title()  
b.author()        