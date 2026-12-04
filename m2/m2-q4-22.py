num = 3
list_a = []
while num < 5: #numが3,4の時に実行される、計２回繰り返す
    for i in range(num,10,3): # numから10未満までの３つずつ増やしたあたりを順番に取得する。
        i -= 6 # iを変更しても、次の繰り返しでrange()から次の値が代入される。
        list_a.append(i) # 変更されたiの値がlist_aに追加される
        num += 1


num = 3
list_a = []
while num < 5 # numが3,4の時に実行される、計2回繰り返す
for i in range(num,10,3): #numから10未満での3つずつ増やしたあたりを順番に習得する
    i -= 6 #iを変更しても、次の繰り返しではrange
