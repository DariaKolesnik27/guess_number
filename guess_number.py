from random import randint


number = randint(1, 100)

def main():
    while True: 
        guess = int(input('Угадайте число от 1 до 100: '))
        
        if guess < number: 
            print('Ваше число меньше того, что загадано.')
        elif guess > number: 
            print('Ваше число больше того, что загадано.')
        else:
            break 

main()
print('Отличная интуиция! Вы угадали число :)')