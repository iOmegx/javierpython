# for i in range(5):
#     print(i+1)

# num=int(input("Ingrese un numero: "))
# for i in range(1,num+1):
#     print("Repeticion", i)

# for i in range(num):
#     print("Repeticion", i+1)

# num=int(input("Ingrese un numero: "))
# for i in range (1,11):
#     print(num,"x",i ,"=", num * i)

notas=int(input("Cuantas notas desea ingresar?"))
suma=0
for i in range (notas):
    n=float(input("Ingrese nota:"))
    suma=suma+n
    prom=suma/notas
print("El promedio final es: ", round(prom,1))
if prom>=4:
    print("Alumno aprobado")
else:
    print("Alumno reprobado")