matriz = []
for i in range(5):
   
    fila = []
    for j in range(5):
        
        numero = int(input(f"Ingrese valores para [{i}][{j}]: "))
        fila.append(numero)
       
    matriz.append(fila)
 
print("\nMatriz ingresada:\n")        
for fila in matriz:
    for numero in fila:
         print (numero, end="\t")
    print()
   
            
