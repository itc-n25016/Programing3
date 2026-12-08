import random

def omikuji():
    number = random.randint(1, 100)

    print(f"乱数：{number}")

    if number == 1:
        print("大吉")
    elif number <= 15:
        print("吉")
    elif number <= 25:
        print("中吉")
    elif number <= 40:
        print("小吉")
    elif number <= 50:
        print("半吉")
    elif number <= 60:
        print("末吉")
    elif number <= 70:
        print("平")
    elif number <= 80:
        print("凶")
    elif number <= 90:
        print("大凶")
    else:
        print("兇")


omikuji()
