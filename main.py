import random

computer=random.choice([-1,0,1])
youstr=input("Enter your choice: ")
yourdict={"s":1,"w":-1,"g":0}
reversedict={1:"Snake",-1:"Water",0:"Gun"}

you=yourdict[youstr]

print(f"you chose {reversedict[you]}\nComputer chose {reversedict[computer]}")

if(computer==you):
    print("It's a DRAW!")
else:
    if(computer==-1 and you==1):
        print("YOU WIN!")
    elif(computer==-1 and you==0):
        print("YOU LOSE!")
    elif(computer==1 and you==-1):
        print("YOU WIN!")
    elif(computer==1 and you==0):
        print("YOU WIN!")
    elif(computer==0 and you==-1):
        print("YOU WIN!")
    elif(computer==0 and you==1):
        print("YOU LOSE!")
    else:
        print("Something Went Wrong!")
