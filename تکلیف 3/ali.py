s=0
x=int(input('enter number 1:'))
while x>0 :
    n=x%10
    s=s+n
    x=x//10
print(s)
