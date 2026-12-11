a=(1,556,5,3,4,5,9,0,5,"Shinam","Vishal",False,True)

# touple is immutable we cannot change touble like string 
print(type(a))

print(a)

num=a.count(5) #to count the occurance of any element in touple

print("occurance of your input no. in the touple is ",num,"times")

pos=a.index(9) #to count the position of element in the touple
print("position of your input value in touple is",pos) 