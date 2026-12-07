from itertools import product

count = 1
for s in product('ВЕКНО', repeat= 5):
    line = '.'.join(s)
    count += 1
    if line[0] == 'О':
        print(count)
        break