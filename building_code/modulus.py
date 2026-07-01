'''
computing n and phi(n)
'''
# p, q = 17, 11

def computing_modulus(p, q):
    n = p * q
    return n

def computing_phi():
    phi = (p - 1)*(q - 1)
    return phi

n = computing_modulus()
print(f"\nmodulus, n is {n}")

phi = computing_phi()
print(f"\ncypher block size is {phi}\n")
