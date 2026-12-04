nams = ['鈴木太郎','田中花子']
print(nams[-2]) #鈴木太郎

list_a = [12,9,13,3,7,10]
list_b = []　#空のリスト
for i in list_a:
    list_b.append(int(i / 2 + 4))
    print(f'私は{list_b[4]}歳です。') # int(7 / 2 + 4) = 7

    month = 0
    for i in list_a[-4:-2]: # [13,3]
        mouth += int(i / 2) # int(13/2) = 6 + 1 = 7
        day = (list_a[2] + 30) // 2 # (13 + 30) // 2 = 21
        print('f{names[1]} の誕生日　: {month}月{day}日') # 田中花子の誕生日:7月21日
        list_c = []
        for i in range(0,12,2): # 0,2,4,6,8, 10の6回繰り返す
            if i % 3 == 2: # 3で割ったあまりが2の場合、つまり2と8
                list_c.pop()
            else:
                list_c.append(i)
                print(f'{nams[-1][-2:]}の誕生日　: {list_c[0]}月{list_c[1]}日')

                names.append(nams[1][0:2] + names[0][2:])
                names += ['小山田明子','小森鈴太郎']
                total = 0
                for s in names:
                    if s.startwith('田'):
                        total += 1
                    elif s.find('鈴') > 0:
                        total += s.find('鈴')
                    elif len(s) > 4:
                        total += len(s)

                        print(total)




