maxf = 0
for n in range(1, 100):
    b = bin(n)[2:]
    if n % 3 != 0:
        b = b + bin((n % 3) * 3)[2:]
    else:
        b = b + b[-3:]
    r = int(b, 2)
    if r <= 170:
        maxf = max(maxf, r)
print(maxf)
