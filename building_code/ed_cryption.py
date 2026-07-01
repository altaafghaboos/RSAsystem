#encrypt and decrypt message

e, d = 91, 51
P = 1001000
C = 19
n = 187

#   C = P**e mod n
#   P = C**d mod n

def mod_expo(payload, expo, n):

    edcryption = 1 #done to act as a starting point
    payload = payload % n #ensures that payload value is within modulus at the start

    while expo > 0: #at expo = 0, loop ends

        if expo % 2 == 1:
            edcryption = (edcryption * payload) % n

        payload = (payload * payload) % n

        expo = expo // 2

    return edcryption

print(f"cypher is {mod_expo(P, e, n)} when plaintext is {P}")
print(f"plaintext is {mod_expo(C, d, n)} when cypher is {C}")
