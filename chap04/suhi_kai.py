year = int(input("生まれた年を入力してください："))
month = int(input("生まれた月を入力してください："))
day = int(input("生まれた日を入力してください："))

total = 0

for number in [year, month, day]:
    while number > 0:
        total += number % 10
        number = number // 10

while total >= 10:
    total = total % 10 + total // 10

print(f"あなたの運命数は{total}です")
