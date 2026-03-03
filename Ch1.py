#算術計算

print(1-2)
print(4*5)
print(7/5)
print(3**2)

#データ型
print(type(10))
print(type(2.718))
print(type("hello"))

#変数
x=10
print(x)

x=100
print(x)

y=3.14
print(x*y)
print(type(x*y))

#リスト

a=[1,2,3,4,5]
print(a)

print(len(a))
print(a[0])
print(a[4])
a[4]=99
print(a)

print(a)
print(a[0:2])
print(a[1:])
print(a[:3])
print(a[:-1])
print(a[:-2])

#ディクショナリ
me={"height":180}
print(me["height"])

me["weight"]=70
print(me)

#ブーリアン
hungry=True
sleepy=False

print(type(hungry))
print(hungry and sleepy)
print(hungry or sleepy)

#if文
hungry=False
if hungry:
    print("I'm hungry")
else:
    print("I'm not hungry")
    print("I'm sleepy")

#for文
for i in [1,2,3]:
    print(i)

#関数
def hello():
    print("hello World!")

hello()

#クラス
class Man:
    def __init__(self,name):
        self.name = name
        print("Initialized!")

    def hello(self):
        print("Hello "+self.name+"!")
    
    def goodbye(self):
        print("Good-bye "+self.name+"!")

class Man2: #クラスとしての存在価値が無さすぎる
    def __init__(self,name):
        self.name = name
        print("Initialized!")

    def hello(self,namae):
        print("Hello "+namae+"!")
    
    def goodbye(self,namae):
        print("Good-bye "+namae+"!")

m=Man("David")
m.hello()
m.goodbye()

print("############お試し###########")

m2=Man2("kiara")
m2.hello("maika")
m2.goodbye("iori")

