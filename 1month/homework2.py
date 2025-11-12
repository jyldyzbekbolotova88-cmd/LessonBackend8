
# Домашка №2
# '',"", """"""?
print('Hello'*5)

#######
print(str(True))
print(str(1.4))
print(str(45))

########
fullname = 'Zhyldyz Bakend Devoloper'
print(fullname[0:6])
print(fullname[7:])

#######
text = 'Advertising companies say advertising is necessary and important. It informs people about new products. Advertising hoardings in the street make our environment colourful. And adverts on TV are often funny. Sometimes they are mini-dramas and we wait for the next programme in the mini-drama. Advertising can educate, too. Adverts tell us about new, healthy products. And adverts in magazines give us ideas for how to look prettier, be fashionable and be successful. Without advertising, life is boring and colourless.But some consumers argue that advertising is a bad thing. They say that advertising is bad for children. Adverts make children \pester\ their parents buy things for them. Advertisers know we love our children and want to give them everything. So they use childrens \pester power\ to sell their products. Finally, consumers say, if there is advertising there must be rules. Some adverts advertise unhealthy things like cigarettes and make people waste their money.'
print(len(text))
count = 0
for letter in text:
    if letter == 's':
        count += 1
print(f"Количество букв 's': {count}") 
print(text.count('t'))
print(text.count('s'))
print(text.count('S'))
text = text.upper()
print(text.count('ADVERT'))
#######
some_string = "Adverts"
s = (some_string[2:5])
print(s)

#############
ad = "Aidana"
av = "Adilet"
smesh = ad[0]+av[0]+ad[1]+av[1]+ad[2]+av[2]+ad[3]+av[3]+ad[4]+av[4]+ad[5]+av[5]
print(smesh[::2])

