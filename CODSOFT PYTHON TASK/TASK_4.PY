import random
options=["rock","paper","scissor"]
user=input("type rock or paper or scissor: ")
computer=random.choice(options)
print(f"\n you choose {user}")
print(f"\n computer choose {computer}")
if user==computer:
    print("its draw")
elif user=="rock":
    if computer=="scissor":
        print("you win:")
    else:
        print("you lose:")    

elif user=="paper":
    if computer=="rock":
        print("you win:")
    else:
        print("you lose:")  

elif user=="scissor":
    if computer=="paper":
        print("you win:")
    else:
        print("you lose:")  
else:
    print("invalid input:")        
