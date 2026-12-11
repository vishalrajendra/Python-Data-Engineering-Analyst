import random
'''
1 for snake
-1 for water 
0 for  gun

'''
computer= random.choice([-1,0,1])

youstr=input("enter your choice:")

youDict={"snake":1,"water":-1,"gun":0}

reverseDict={1:"snake",-1:"water",0:"gun"}

you= youDict[youstr]

print(f"you choose {reverseDict[you]} \n computer choose {reverseDict[computer]}")

if(computer==you):
    print("match draw!")

else:    

 if(computer==-1 and you==1):
    print("you are the winner!")

 elif(computer==-1 and you==0):
    print("you are the looser!")

 elif(computer==1 and you==-1):
    print("you are the looser!")

 elif(computer==1 and you==0):
    print("you are the winner!")

 elif(computer==0 and you==-1):
    print("you are the winner!")

 elif(computer==0 and you==1):
    print("you are the looser!")

 else:
    print("something went wrong")