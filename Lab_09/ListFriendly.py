peoples =["Rehman","Zeshan","Ali","Hadi"]
for i in range(0,len(peoples)):
    if(i<len(peoples)-1):
        print("You invite",peoples[i])
    else:
        print(peoples[i],"is not coming")
        
peoples.pop() #remove the last element of the list
peoples.append("Hammad") #insert the "Hammad"
print("\nAfter editing the origin list\n")
for people in peoples:
    print("You invite",people)        
