'''
write a small program that:
    1. accepts p and q as input
    2. computes n and phi(n)
    3. finds e and d
    4. encrypts and decrypts a message

restrictions:
    1. do NOT use cryptographic libraries
    2. you must implement:
        1. gcd function
        2. extended euclidean algorithm
        3. modular exponentiation
'''

import math
import random

#input the prime numbers
#checking if the number is in fact prime
def pq_in():

    while True:
        num = int(input("Enter prime number: "))
        if num < 2:
            print("Number is not prime")
            continue

        #only checking up to the square root of the number
        #done to reduce the number of pass through    
        sqrt_num = int(math.sqrt(num))
        is_prime = True
        
        # Check for factors
        for i in range(2, sqrt_num + 1): # Added +1 to include the square root
            #checking if number is divisible
            if num % i == 0:
                print("Number is not prime")
                is_prime = False
                break
       
        if is_prime:
            return num

#computing n, the modulus
def computing_modulus():
    n = p * q
    return n

#computing phi(n)
def computing_phi():
    phi = (p - 1)*(q - 1)
    return phi

#finding gcd of encryption exponent and phi(n)
def rprime_check(a, b):
    while b != 0: #if 'b' = 0, 'a' would be the gcd by default
        remainder = a % b 
        a = b #replacing 'a' with 'b' on RHS of equation 
        b = remainder #replacing 'b' with the remainder on RHS of equation
    return a

#extended euclid algorithm to find decryption exponent
def extended_euclid(phi, e):
    a, b = phi, e #done for convenience/convention
    x, xback = 0, 1 #coeff of phi
    y, yback = 1, 0 #coeff of e
    
    while b != 0: #if 'b' = 0, then algorithm is not executable
        coeff = a // b #finding the coefficient of 'b'
        a, b = b, a % b #replacing 'a' and 'b' to go down the algorithm
                        #done to find gcd

        #'x' and 'y' are stand ins for 'a' and 'b' to extend the algorithm
        #better understanding while going up
        xback, x = x, xback - coeff * x #backward substitution to find coeff of phi
        yback, y = y, yback - coeff * y #backward substitution to find coeff of e
        #xback and yback are the previous values of x and y for back substitution

        '''
        a, b = b, a%b
        xback, x = x, xback - coeff * x
        yback, y = y, yback - coeff * y

        two initialisations are done at the same time as they are in relation to each other
        > doing it like that allows the true value of a and b to be used
        > doing them one at a time would use the updated value
            > a would already be replace by b before being divided by b
        '''

    return yback



print()

#input of p and q
while True:
    p, q = pq_in(), pq_in()
    if p != q:
        break
    else:
        print("p and q should be distinct prime numbers")
#print(f"p = {p} and q = {q}")

#computing of n
n = computing_modulus()
'''print(f"\nmodulus, n is {n}")'''

#computing of phi(n)
phi = computing_phi()
'''print(f"\ncypher block size, phi is {phi}\n")'''

#choosing the encryption exponent
while True:  

    #encrytion exponent is chosen at random
    e = random.randint(2, phi)
    #finding the gcd of e and phi(n)
    divisor = rprime_check(phi, e)

    #checking if the gcd of is 1
    #if gcd is not one, go through loop again
    if divisor == 1:
        '''print(f"encryption exponent is {e}")'''
        #break out of loop is e and phi(n) are relatively prime
        break

while True:
    #finding the decryption exponent
    d = extended_euclid(phi, e)
    #ensuring d is positive
    d = d % phi 
    '''print(f"decryption exponent is {d}")'''
    if d == e: #making sure that private and public keys arent the same
        print("Error: Keys are duplicates")
    else:
        break

print(f"your private key is ({d}, {n})")
print(f"your public key is ({e}, {n})")

#space before next command
print()
