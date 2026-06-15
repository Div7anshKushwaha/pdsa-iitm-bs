#3
s = "This is the sample string"
L = ["a","e","i","o","u"]
def vowel(p):
    count = 0
    for char in p:
        if char.lower() in L:
            count += 1
    return count
        
print(vowel(s))

#4

def palidrome(a):
    a = str(a)
    if a == a[::-1]:
        print("true")
    else:
        print("false")    

print(palidrome(12312))        


#1

def frequent(L):
    f = 0
    a = L[0]
    for i in L:
        






