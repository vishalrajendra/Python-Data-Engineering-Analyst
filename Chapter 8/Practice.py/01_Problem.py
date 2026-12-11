a=int(input("enter your no.:"))
b=int(input("enter your no.:"))
c=int(input("enter your no.:"))


def grt(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>a and c>b):
     return c

print(grt(a,b,c))
    