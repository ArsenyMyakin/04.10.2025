#Переменная - именновая ячейка в памяти
test = 10
user_name="Alice"#строковый тип - string (str)
max_value=100#численный тип - intereg (int)
our_float= 1.6#число с плавающей точкой (float)
logical=True# True/False (1 или 0) - boolean (bool)

# id - возвращает адрес в памяти
print(id(user_name), max_value, our_float, logical)
a=2
b=2345634
a=b
print(id(a) ,id(b) )

#определяет тип переменной (объекта)
a=123
print(type(a))

a="1"
a=int(a)#переводит в int
print(type(a),a)
a=float(a)#переводит в float
print(type(a),a)
a=str(a)#переводит в str
print(type(a),a)
a=bool(a)#переводит в bool (логический тип)
print(type(a),a)
#Задача 1
name="Арсений"
print(name)

#Задача 2
age=15
print("Мне", age, "лет")

a= "Текст"
#a - имя, а[index: int]
#index начинается с 0
#index целое число
print(a[1]) # синтаксис получения элемента по индексу

my_list=[1,2,"privet",4,5] #тип данных (list)
print(my_list[2].__sizeof__()) #показывает размер в битах

my_list1=[1,2,3,4,5,6,7,8,9,10] #в питоне нет массивов (list)
# * / + - (базовые операторы)
print(my_list1[1]/3)

#{} - dict (словарь) в качестве аргументов ключ:значение
dictonary={"a":10}
print(dictonary["a"])

a=int(input("Print text:"))
print("You print:",a)

#Задача 3
a=int(input("Введите первое число:"))
b=int(input("Введите второе число:"))
print(a+b)


#Кортеж - набор неизменяемых данных (tuple)
a=(1,2,3,4,5,6,7,8)
print(a, type(a))


#set - набор упорядочных уникальных значений (неизменяемых)
a={1,2,3,4,5,5}
print(a, type(a))


a=["раз", "два", "три"]
print(a[0], a[1],a[2],sep='-')

#Как вводить через пробел
a=input().split("")
print(a[0],a[1],a[2],sep=':')






