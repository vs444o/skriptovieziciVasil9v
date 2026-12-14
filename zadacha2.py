print("Vhod: ")
N = int(input(""))
if N < 1:
    print("Nevalidno chislo")
    exit()

suma = 0
sume = 0
multip = 1
for i in range(1,N+1):
    suma += i
    multip *= i
    if i%2 == 0:
        sume += i

print("Izhod: ")
print("Suma: ",str(suma))
print("Suma na chetnite: ",str(sume))
print("Proizvedenie: ",str(multip))