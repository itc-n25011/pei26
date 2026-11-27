
def fukuri(ganpon, nenri, nensu):  # 複利
    zandaka = ganpon * 10000  # 元本は万円単位なので10000をかける
    for i in range(nensu):  # 年数分繰り返す
        zandaka += zandaka * nenri
    return int(zandaka)  # 複利の残高


def tanri(ganpon, nenri, nensu):  # 単利
    zandaka = ganpon * 10000
    for i in range(nensu):
        zandaka += ganpon * 10000 * nenri
    return int(zandaka)


def hikaku(ganpon, nenri, nensu):  # 複利の方が高くなるか比較
    print(f'元本{ganpon}万円、年利{nenri:.0%}で{nensu}年間預けた場合')
    fu = fukuri(ganpon, nenri, nensu) / 10000
    ta = tanri(ganpon, nenri, nensu) / 10000
    print(f'複利のほうが{fu - ta:.1f}万円多く受け取ることができます。')


def hitsuyou_nensu(ganpon, nenri, uketori):
    print(f'年利{nenri:.0%}で利子を{uketori}万円うけとるには')

    kaku_f = 0  # 複利計算の一時変数（利子）
    year_f = 0  # 複利の年数

    while kaku_f < uketori * 10000:
        year_f += 1
        kaku_f = fukuri(ganpon, nenri, year_f) - ganpon * 10000

    kaku_t = 0  # 単利計算の一時変数（利子）
    year_t = 0  # 単利の年数

    while kaku_t < uketori * 10000:
        year_t += 1
        kaku_t = tanri(ganpon, nenri, year_t) - ganpon * 10000

    print(f'複利で{year_f}年、単利で{year_t}年かかります。')


hikaku(10, 0.17, 10)
hitsuyou_nensu(10, 0.10, 20)

