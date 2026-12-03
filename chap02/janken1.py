import random

win = 0
lose = 0
draw = 0

while True:
    print(f"勝ち：{win} 負け：{lose} あいこ：{draw}")
    while True:
        player = input("r(グー)、p(パー)、s(チョキ)、q(終了)を入力してください：")
        if player == "q":
            break
        elif player == "r" or player == "p" or player == "s":
            break
        else:
            print("正しく入力してください")

    if player == "q":
        break
    print(f"あなたの手：{player}")
    computer = random.choice(["r", "p", "s"])
    print(f"コンピュータの手：{computer}")
    if player == computer:
        print("あいこです")
        draw += 1

    elif (player == "r" and computer == "s") or \
         (player == "p" and computer == "r") or \
         (player == "s" and computer == "p"):
        print("あなたの勝ちです")
        win += 1

    else:
        print("あなたの負けです")
        lose += 1

print("ゲーム終了！")
print(f"最終結果：勝ち {win}回、負け {lose}回、あいこ {draw}回")
