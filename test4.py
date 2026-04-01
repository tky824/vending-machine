import sqlite3
conn = sqlite3.connect("vending_machine.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS drinks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price INTEGER
)
""")

conn.commit()

cursor.execute("INSERT INTO drinks (name, price) VALUES ('コーラ',120)")
cursor.execute("INSERT INTO drinks (name, price) VALUES ('水',80)")
cursor.execute("INSERT INTO drinks (name, price) VALUES ('お茶',100)")
conn.commit()

# 最初に戻るためのwhile
while True:
    mode = input("1:購入 2:編集 を選んでください:")

    if mode == "1":

        cursor.execute("SELECT name, price FROM drinks")
        rows = cursor.fetchall()

        for row in rows:
            print(row[0], row[1])

        while True:
            drink = input("購入する飲み物を選んでください")

            found = False
            for row in rows:
                if drink == row[0]:
                    found = True
                    price = row[1]
                    break

            if found:
                break
            else:
                print("違います")

        while True:
            money_input = input("金額を入力してください")

            if money_input == "":
                print("金額を入力してください")
                continue

            money = int(money_input)

            if money < price:
                print("金額がたりません")
                continue

            break

        while True:
            if money < price:
                lack = price - money
                print("あと" + str(lack) + "円足りません")
            else:
                change = money - price
                print("購入できました")
                print("お釣りは" + str(change) + "円です")
                break

        again = input("続けますか?(yes/no):")

        if again == "no":
            print("終了します")
            break
        elif again == "yes":
            print("もう一度購入します")
            continue
        else:
            print("yesかnoを入力してください")

    elif mode == "2":
        print("編集機能は未実装です")

    # PR用に追加