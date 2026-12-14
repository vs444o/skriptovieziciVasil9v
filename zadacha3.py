print("Vhod: ")
k = int(input(""))
if k < 1 or k > 10:
    print("Nevalidno chislo")
    exit()

suma = 0
count = 0    
for i in range(1,11):
    res = i * k
    suma += res
    if res%2 == 0:
        count += 1 
    print(str(k)," x ",str(i)," = ",str(res))

print("Chetni rezultati: ",str(count))
print("Suma: ",str(suma))    