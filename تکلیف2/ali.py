p=0
x=int(input('enter number :'))
for i in range(5):
    a=x%10
    p=p*10+a
    x=x//10
    print(p)