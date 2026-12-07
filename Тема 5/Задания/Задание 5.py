# Решение
for n in range(100, 1000):
    b = bin(n)[2:]
    b = b.replace('0', '*').replace('1', '0').replace('*', '1')
    r = int(b, 2)
    z = n - r
    if z == 999:
        print(n)
        break





answer = ...

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(5, 5, answer, '7f975a56c761db6506eca0b37ce6ec87'))