import random

def omikuji():
    number = random.randint(1, 10)

    print(f"乱数：{number}")

    if number == 1:
        print("大吉")
    elif number <= 3:
        print("中吉")
    elif number <= 7:
        print("小吉")
    elif number <= 9:
        print("吉")
    else:
        print("凶")


omikuji()
