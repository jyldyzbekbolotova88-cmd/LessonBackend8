# оператор * args - arguments
def Pechat(*args):
    print(args)

Pechat('34','jhel',) 
#####
def sum2(*args):
    total = 0
    for i in args:
        total += i
        print(total)
sum2(5,7) 

###### **kwargs - keyword argument - dict
def show(**kwargs):
    print(kwargs)
    show(name = 'Бека', age= 21, city = 'Bishkek')
#####
def point(student,**kwargs):
    print(f"Имя:{student}")    
    for name , ball in kwargs.items():
        print("Название:{name},Балл: {ball}") 
point('aisu', english=30, matem=20, geog=50) 

######
def pets(owner,**kwargs):
    print(f"Владелец:{owner}")
    for k,v in kwargs.items():
        print(k,v)
pets('Umar',dog = 'Bobik', cat = "felix")        

#######
def demo (*args, **kwargs):
    print('args',args)
    print('kwargs',kwargs)

class Studens:
    def __init__(self,name,**info):
        self.name = name
        self.info = info
s = Studens('Nurai',age = 18, course = 'Python',city = 'Manas') 
print(s.name,s.info)       

my_str = "frg5gth57ubdfh67"  
num= []
for a in my_str:
    if a.isdigit():
        num.append(a)
print(num)  
