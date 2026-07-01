while True:
    
    #encrytion exponent is chosen at random
    e = random.randint(2, phi)
    #finding the gcd of e and phi(n)
    divisor = rprime_check(phi, e)
    
    #finding decryption exponent
    d = extended_euclid(phi, e)
    #ensuring d is positive
    d = d % phi
    
    #checking if conditions meet for tenable keys
    if divisor == 1 and d != e:
        #if gcd is not one, go through loop again
        #if d and e are not distinct, go through loop again
        break
