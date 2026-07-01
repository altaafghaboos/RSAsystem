#entering either plaintext or cyphertext
#converting to numerical value
#getting either cyphertext or plaintext

'''
> convert string into list consisting of each index
> find ord number of each index
> add them to another list
> run each index through algorithm
> add to another list
> convert back to letter
> add together for new string
'''
e, d, n = 91, 51, 187

#initialising the starting and resulting string lists
start_list = []
start_unilist = []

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



P = input("Type in your message: ")

'''for i in range (len(P)):
    plain_list.append(P[i])
    unicode = ord(P[i])
    uniplain_list.append(unicode)'''

#function to break down string
start_unilist = startlists(P)
end_str = algonum(start_unilist, e, n)

#print(f"{plain_list}\n{plain_unilist}")
print(f"message is {end_str}")
