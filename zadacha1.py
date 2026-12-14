N = int(input(""))
if N <= 0:
    print("Nevaliden broi")
    exit()
pos = 0
neg = 0
zeros = 0    
for i in range (0,N):
    x = int(input(""))


    if x > 0:
        pos += 1
    elif x < 0:
        neg += 1
    else:
        zeros += 1
print("Izhod:")
print("Polojitelni: ",str(pos))                
print("Otricatelni: ", str(neg))
print("Ravni na nula: ",str(zeros))