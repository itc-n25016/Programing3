seiza = [
    "山羊座", "水瓶座", "魚座", "牡羊座",
    "牡牛座", "双子座", "蟹座", "獅子座",
    "乙女座", "天秤座", "蠍座", "射手座"
]

keyword = [
    "I keep ...（私は持ち続ける）",
    "I solve ...（私は解明する）",
    "I believe ...（私は信じる）",
    "I exist.（私は存在する）",
    "I have ...（私は所有する）",
    "I choose ...（私は選択する）",
    "I sense ...（私は感じる）",
    "I will ...（私は〜する）",
    "I analyze ...（私は分析する）",
    "I balance ...（私はバランスをとる）",
    "I want ...（私は要求する）",
    "I experience ...（私は体験する）"
]

border = [20, 19, 21, 20, 21, 22, 23, 23, 23, 24, 23, 22]

month = int(input("生まれた月を入力してください："))
day = int(input("生まれた日を入力してください："))

index = month - 1

if day >= border[month - 1]:
    index = index + 1

if index == 12:
    index = 0

print(f"あなたの星座は{seiza[index]}です")

print(f"キーワードは「{keyword[index]}」です")
