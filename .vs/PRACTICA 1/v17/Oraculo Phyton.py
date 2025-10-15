def oraculo():
    inicio=input("Quieres iniciar el oraculo? (si/no) ")
    if inicio.lower() == "si":
     print ("Bienvenido al oráculo de Python")
     nombre=str(input("¿Cual es tu nombre? "))
     print("Hola",nombre)
     año=int(input("¿En que año naciste? "))
     edad=2025-año
     print("tu edad es ",edad)
     numsuert=int(input("Dame un numero de la suerte del 1 al 4 "))
     while numsuert >= 1 and numsuert <= 4:
         if numsuert == 1:
             print("Tu color de la suerte es azul")
             break
         elif numsuert == 2:
             print("Tu color de la suerte es rojo")
             break
         elif numsuert == 3:
             print("Tu color de la suerte es verde")
             break
         elif numsuert == 4:
             print("Tu color de la suerte es amarillo")
             break

