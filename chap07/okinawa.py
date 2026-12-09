# 沖縄県の情報を辞書に設定
okinawa = {
    "県花": "デイゴ",
    "県鳥": "ノグチゲラ",
    "県魚": "タカサゴ",
    "県のお菓子": "サーターアンダギー"
}

# 辞書のキー一覧を表示
print(okinawa.keys())

# 調べたいものを入力
item = input("沖縄の何を調べますか：")

# 辞書にキーがあるか確認
if item in okinawa:
    print(okinawa[item])
else:
    print("そのデータはありません")
