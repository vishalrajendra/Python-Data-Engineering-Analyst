
def FtoC(f):
    return 5*(f-32)/9

f=int(input("Enter tem. in F:"))
celcious=FtoC(f)
print(f"tem. in Celsius is {round(celcious,2)}")