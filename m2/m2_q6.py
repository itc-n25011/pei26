def fukuri(ganpon , nenri , nensu): #複利
    zandaka = ganpon * 10000 　#元本は万単位なので10000をかける
    for i in range(nesu): # 年数分繰り返す
        zandaka
        return int(zandaka) # 複利の残高

def tanri(ganpon , nenri , nensu): #単利
    zandaka = ganpon * 10000 
    for i in range(nesu):
        zandaka += ganpon * 10000 * nenri 
        return int(zandaka)

def hikaku(ganpon , nenri , nensu): # 複利の方が高くなるか比較
    print(f'元本{ganpon}万円, 年利{nenri:.0%}で{nensu}年間預けた場合')
    fu = fukuri(ganpon, nenri, nensu) / 10000
    ta = tanri(ganpon, nenri, nensu) / 10000
    print(f'複利の方が{}万円多く受け取ることができます')

def hitsyou_nensu(ganpon, nenri, uketori):
    print(f'年利{nenri:.0%}で利子を{uketori}万円受け取るには')
    kaku_f = 0　# 単利計算の一時変数(利子）
    year_f = 0　# 単利の年数
    while kaku_f < :
        kaku_f = fukuri(ganpon , nenri, year_f + 1 ) - ganpon * 10000
        year_t += 1　# 年数を増やす
        print(f'複利で{year_f}年,単利で{year_t}年かかります')

        hikaku(100, 0.05, 10)
        hitsuyou_nensu(100, 0.05, 300)
