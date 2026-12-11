a=int(input("enter your no.:"))

def sum(n):
    if(n==1):
        return 1
    return sum(n-1)+n
print(sum(a))

