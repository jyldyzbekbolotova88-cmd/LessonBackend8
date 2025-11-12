import math

def litres(time):
   litres = time*0.5
   rounded_litres = math.floor(litres)
   return rounded_litres
   

time = 7.8
result = litres(time)
print(f'За {time} часов выпьет {result} литров.')
