from random import randint
b = randint(1,100)
while True:
    a = int(input())
    if a > b:
        print('Загаданное число ментше')
    if a < b:
        print('Загаданное число больше')
    if a == b:
        break
print('Вы отгадали число')