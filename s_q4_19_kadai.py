
# == と is の違い

a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)
print(a is b)
print(a is c)

# Noneとの比較

d = None

if d is None:
    print('dはNoneです。')
else:
    print('dはNoneではありません。')

if a is not None:
    print('aはNoneではありません。')

