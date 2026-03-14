#1. Uso básico de while 
num=1
while (num<=5):
    print(num, " ")
    num+=1 #en otros lenguajes funcionaba y aquí tambien me funcionó jeje. básicamente es aumentar en 1 la variable num

#2. ciclo FOR
frutas=["manzana", "plátano", "naranja"]
for p in frutas:    #p tendrá el valor de cada fruta en la lista frutas
    print(p)

#3. Crea un ciclo for que recorra los números del 1 al 10. Si encuentra un número par, imprime "Par", si es impar, imprime "Impar". 
for p in range(1,11):
    if (p%2==0): #aquí usé el módulo del número guardado en la variable p, si el módulo es 0 significa que es par
        print(p," es un número par.")
    else:
        print(p, " es un número impar.")

#4. Escribe un ciclo while True que solicite ingresar un número. El ciclo debe terminar si el número ingresado es  0. Usa break para salir. 
while True:     #primeramente esto es un loop infinito
    x=int(input("Ingrese un número, ingrese 0 si quiere terminar el programa: "))
    if(x==0):
        print("Ingresó 0, saliendo del programa ...")
        break   #aquí podemos salir del loop solo si fue ingresado el 0

#5. Escribe un programa que imprima una tabla de multiplicar del 1 al 3, usando un ciclo for dentro de otro for.
for p in range(1,4):    #aqui defino la cantidad de tablas, en este caso son las tablas del 1 al 3 y como el metodo range() toma el segundo argumento -1 tiene puesto un 4 
    print("------------------------")    #aquí intento hacer un pequeño encabezado para una mejor lectura
    print("| T A B L A   D E L   ",p ,"|")
    print("------------------------")
    for i in range (1,11): #este ciclo for se encarga de llenar las tablas con las variables p (base de la tabla 1,2,3) y variable i (multiplicación del 1-10)
        multi=p*i
        print("    ",p," * ",i," = ",multi) #esto tiene espacios entremedio solo de forma estética para intentar centrar la tabla

#6. Recorre una lista de nombres. Si el nombre es "Juan", omítelo usando continue. Imprime todos los demás. 
nombres=["Pedro","María","Álvaro","Juan","Gokú"]
for p in nombres:   #este ciclo recorre toda la lista con nombres 
    if (p=="Juan"):
        continue    #solo en el nombre Juan se saltará mientras el resto se mostrará en pantalla
    else:
        print(p," ")


