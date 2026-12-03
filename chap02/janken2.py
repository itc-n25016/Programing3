import random

player_score = 0
computer_score = 0
player_finger = 18
computer_finger = 18

for i in range(1, 11):
    print(f"\n--- {i}回目 ---")
    print(f"あなたの残り指：{player_finger}本")
    print(f"コンピュータの残り指：{computer_finger}本")
    hands = ["r", "p", "s"]
    available = [h for h in hands
                 if {"r": 0, "p": 5, "s": 2}[h] <= computer_finger]

    computer = random.choice(available)
    while True:
        player = input("r(グー)、p(パー)、s(チョキ)、q(終了)：")
        if player == "q":
            player_score -= 1
            break
        elif player in ["r", "p", "s"]:
            finger = {"r": 0, "p": 5, "s": 2}[player]
            if finger <= player_finger:
                break
            else:
                print("指の本数が足りません")
        else:
            print("r、p、s、qのいずれかを入力してください")

    if player == "q":
        break
    print(f"あなたの手：{player}")
    print(f"コンピュータの手：{computer}")
    player_finger -= {"r": 0, "p": 5, "s": 2}[player]
    computer_finger -= {"r": 0, "p": 5, "s": 2}[computer]
    point = 2 if i == 6 or i == 10 else 1
    if player == computer:
        print("あいこです")
    elif (player == "r" and computer == "s") or \
         (player == "p" and computer == "r") or \
         (player == "s" and computer == "p"):

        print("あなたの勝ちです")
        player_score += point
    else:
        print("コンピュータの勝ちです")
        computer_score += point

player_score -= player_finger
computer_score -= computer_finger

print("\n--- ゲーム終了 ---")

print(f"あなたの最終得点：{player_score}点")
print(f"コンピュータの最終得点：{computer_score}点")

if player_score > computer_score:
    print("あなたの勝ちです！")

elif player_score < computer_score:
    print("コンピュータの勝ちです！")

else:
    print("引き分けです！")
