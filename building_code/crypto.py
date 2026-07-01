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

#initialising the lists for encryption/decryption
start_list = [] #string list of input message
start_unilist = [] #unicode list of string input message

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

#modular exponentiation is the encryption/decryption algorithm
def mod_expo(payload, expo, n):

    #done to act as a starting point
    edcryption = 1 #because any_num**1 is 1
    payload = payload % n #ensures that payload value is within modulus at the start

    while expo > 0: #at expo = 0, loop ends

        #making exponential
        if expo % 2 == 1:
            edcryption = (edcryption * payload) % n

        #square payload for next phase of modular exponentiation
        payload = (payload * payload) % n

        #going down the binary stream of payload**expo
        expo = expo // 2

    return edcryption

#turning string into list for calculation
def startlists(text):
    for i in range (len(text)):
        #making the list
        start_list.append(text[i])
        unicode = ord(text[i]) #converting string to unicode value

        #add unicode value to new list
        start_unilist.append(unicode) #for calculation
    return start_unilist

#turning into cypher text
def algonum(unicode_list, expo, n):

    #initialise cypher text
    code_str = ''

    #going through list of unicode value of input string
    for i in range (len(unicode_list)):
        #initialise variable to go through encryption/decryption algorithm
        codestart = int(unicode_list[i]) #convert to integer
        #encryption/decryption algorithm
        codeend = (mod_expo(codestart, expo, n))

        #making the resulting string
        charcode = chr(codeend) #converting unicode back to string
        code_str = code_str + charcode #making the list of words
    return code_str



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

#finding the decryption exponent
while True:
    #found through function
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


while True:
    eord = input("\nencryption or decryption? ")
    eord = eord.lower()

    if eord == "encryption":
        M = input("Type in your message: ")
        start_unlist = startlists(M) #breaking string into list
        end_str = algonum(start_unilist, e, n) #getting cyphertext
        
        print(f"Message is: {end_str}")

        contd = input("New message?")
        contd = contd.lower()
        if contd == "no":
            break
                
    elif eord == "decryption":
        M = input("Type in your message: ")
        start_unlist = startlists(M) #breaking string into list
        end_str = algonum(start_unilist, d, n) #getting plaintext

        print(f"Message is: {end_str}")

        contd = input("New message?")
        contd = contd.lower()
        if contd == "no":
            break
            
    else:
        print("Syntax Error")

#space before next command
print()
