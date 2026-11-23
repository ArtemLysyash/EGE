import itertools
count = 0
for s in itertools.product('РЕГИНА', repeat= 5):
    line = ''.join(s)
    if line.count('Н') == 1 and line[0] = 'Р' :
        count += 1
print(count)