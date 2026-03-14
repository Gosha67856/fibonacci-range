s, e = map(int, input().split())

a = 0
b = 1
numbers = []

while a <= e:
    if a >= s:
        numbers.append(a)
    
    # Считаем следующее число
    tmp = a
    a = b
    b = tmp + b

if len(numbers) > 0:
    for n in numbers:
        print(n, end=' ')
else:
    print("В заданном диапазоне нет чисел Фибоначчи")
