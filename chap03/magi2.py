import random

def casper():
    number = random.randint(1, 100)
    if number <= 50:
        return 0
    else:
        return 1


def balthasar():
    number = random.randint(1, 100)
    if number % 2 == 1:
        return 0
    else:
        return 1


def melchior(gian):
    number = random.randint(1, 100)

    if len(gian) % 2 == 1:
        if number <= 50:
            return 0
        else:
            return 1
    else:
        if number <= 50:
            return 1
        else:
            return 0


gian = input("議題はなんですか >> ")

print("[審議中]")

result1 = casper()
result2 = balthasar()
result3 = melchior(gian)

if result1 == 0:
    print("Casper ... 可決")
else:
    print("Casper ... 否決")

if result2 == 0:
    print("Balthasar ... 可決")
else:
    print("Balthasar ... 否決")

if result3 == 0:
    print("Melchior ... 可決")
else:
    print("Melchior ... 否決")

print("[決議]")

if result1 + result2 + result3 < 2:
    print("可決されました")
else:
    print("否決されました")
