#find e and d

import math
import random

p, q, n, phi = 17, 11, 187, 160

def rprime_check(a, b):
    while b != 0:
        remainder = a % b
        a = b
        b = remainder
    return a

def extended_euclid(phi, e):
    a, b = phi, e
    x, xback = 0, 1 #coeff of phi
    y, yback = 1, 0 #coeff of e
    
    while b != 0:
        quotnt = a // b
        a, b = b, a % b

        xback, x = x, xback - quotnt * x
        yback, y = y, yback - quotnt * y

    return yback



while True:  
    e = random.randint(2, phi)
    divisor = rprime_check(phi, e)

    if divisor == 1:
        print(f"encryption exponent is {e}")
        break

d = extended_euclid(phi, e)
d = d % phi #ensuring d is positive
print(f"decryption exponent is {d}")


