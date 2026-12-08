import random

def casper():
    return random.randint(0, 1)

def balthasar():
    return random.randint(0, 1)

def melchior():
    return random.randint(0, 1)

gian = input("議題はなんですか >> ")

print("[審議中]")

result1 = casper()
result2 = balthasar()
result3 = melchior()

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

# 多数決
print("[決議]")

if result1 + result2 + result3 < 2:
    print("可決されました")
else:
    print("否決されました")
