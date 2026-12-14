i = 0
suma = 0
count = 0
while True:
    n = int(input(""))
    if n==0 and i==0:
        print("Nqma ocenki")
        exit()
    if n==0:
        break
    if n > 6 or n < 2:
        print("Nevalidna ocenka ")
        continue
    suma += n
    if n == 6:
        count += 1
    i += 1    
print("Izhod: ")
j = float(suma) / float(i)
print("Sreden uspeh: ",str(round(j, 3)))
print("Otlichni: ",str(count))