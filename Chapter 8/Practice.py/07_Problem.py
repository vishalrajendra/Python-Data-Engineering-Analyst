a=input("enyer your word to remove:")
def remove(l,word):
    n=[]
    for item in l:
        if not(item==word):
            n.append(item.strip(word))
    return n        
        
       
        
    
l=["Vishal","Gyanendra","Ashish","Jack"]
print(remove(l,a))