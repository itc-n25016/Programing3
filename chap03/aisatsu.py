def aisatu(name, time):
    if time == 1:
        print(f"{name}さん、おはようございます")
    elif time == 2:
        print(f"{name}さん、こんにちは")
    elif time == 3:
        print(f"{name}さん、こんばんは")
    elif time == 4:
        print(f"{name}さん、おやすみなさい")


name = input("名前を入力してください：")
time = int(input("時間帯を入力してください（朝:1、昼:2、晩:3、寝る前:4）："))

aisatu(name, time)
