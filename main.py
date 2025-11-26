print('no1')
class Book:
    def __init__(self,fulname,name,cost):
        self.muallif=fulname
        self.nom=name
        self.narx=cost
Book1=Book("Shahlo","pomidor","4 000")
print(Book1.muallif)
print(Book1.nom)
print(Book1.narx)

print('no2')
class Person:
    def __init__(self,name,age):
        self.ism=name
        self.yosh=age
person1=Person("Unknown","12")
print(person1.ism)
print(person1.yosh)

print('no3')

print('no4')
class About_myself:
    def __init__(self,name,age,subject,color):
        self.ism=name
        self.yosh=age
        self.fan=subject
        self.rang=color
myself=About_myself("Shahlo","12","IT","Blue,Black")
print(myself.ism)
print(myself.yosh)
print(myself.fan)
print(myself.rang)

print('no5')
class Spring:
    def __init__(self,name,color):
        self.nomi=name
        self.rangi=color
bahor=Spring('Bahor','pushti')

class Autumn:
    def __init__(self,name,color):
        self.nomi=name
        self.rangi=color
kuz=Autumn('Kuz','Olovrang')

print("Bahor:", bahor.nomi,bahor.rangi)
print("Kuz:",kuz.nomi,kuz.rangi)