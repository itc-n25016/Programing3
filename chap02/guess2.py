import random

score = 5
count = 10

while count > 0:
    r = random.randint(1, 10)
    n = input("1～10の数を入力してください（0で終了）：")
    if n == "0":
        break
    if not n.isdigit():
        break
    n = int(n)
    if n == r:
        print("正解です！")
        score += 10
        count -= 1
    else:
        print(f"残念！ 正解は{r}でした")
        score -= 1
        count = 10
    print(f"現在のスコアは{score}点です")

if count == 0:
    print("パーフェクト達成！！")
    score += 100

print(f"ゲーム終了！ 最終スコアは{score}点です")
