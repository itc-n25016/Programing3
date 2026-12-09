year = input("生まれた年を入力してください：")
month = input("生まれた月を入力してください：")
day = input("生まれた日を入力してください：")

total = 0

for n in year + month + day:
    total += int(n)

while total >= 10:
    number = 0

    for n in str(total):
        number += int(n)

    total = number

print(f"あなたの運命数は{total}です")
