'''
accepts p and q as inputs
    > need to make sure that those are prime numbers
'''
import math

def p_in():
    while True:
        p = int(input("Enter first prime: "))
        if p < 2:
            print("Number is not prime")
            continue
            
        sqrt_p = int(math.sqrt(p))
        is_prime = True
        
        # Check for factors
        for i in range(2, sqrt_p + 1): # Added +1 to include the square root
            if p % i == 0:
                print("Number is not prime")
                is_prime = False
                break
        
        if is_prime:
            return p

def q_in():
    while True:
        q = int(input("Enter second prime: "))
        if q < 2:
            print("Number is not prime")
            continue
            
        sqrt_q = int(math.sqrt(q))
        is_prime = True
        
        # Check for factors
        for i in range(2, sqrt_q + 1): # Added +1 to include the square root
            if q % i == 0:
                print("Number is not prime")
                is_prime = False
                break
        
        if is_prime:
            return q

p, q = p_in(), q_in()
print(f"p = {p} and q = {q}\n")         
