a=input("enter your name: ")
for i in a:
    if i=="A" or i=="a":
        print(" A is found")
        break
    else:
        print("A not found")

s=10
while s>0:
    s=s-1
    if s==3:
        
        continue
    print(s)

for x in range(20):
    if x%10==0:
        print("messi")
    elif x%5==0:
        print("haha")
    elif x%15==0:
        pass
    elif x%7==0:
        print("sui")
    