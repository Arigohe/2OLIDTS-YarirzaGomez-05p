"""aves=["Loro Gris","Paloma de Diamante","Loro verde"]
print("Los valores de la lista de antes de insertar son: \n")
for ave in aves: 
    print(ave, end=", ")
print("\n")
aves.append("Guacamaya")
aves.append("Periquitos")
aves.append("cacatua") 
print("Los valores de la listan despues de insertar son: \n")
for i in aves:
    print(i,end=", ")
print("\n")"""

def pop_arreglo_aves(arreglo):
    for i in arreglo:
        ##print(i, end="\n")
        print(i, end=", ")
    print("\n")
    return arreglo



def pop_arreglo_aves():
    print("")
def push_arreglo_aves(arreglo):
    arreglo_final=[]
    arreglo.append("Guacamaya")
    arreglo.append("Periquitos")
    arreglo.append("cacatua") 
    print("Los valores de la listan despues de insertar son: \n")
    for i in arreglo:
        print(i,end=", ")
    print("\n")
    arreglo_final=arreglo
    return arreglo_final
def arreglo_aves(arreglo_original):
    print("Los valores iniciales del arreglo son \n")
    for ave in arreglo_original:
        print(ave, end=", ")
    print("\n")
def main():
    aves=["Loro gris","Paloma De Diamante","Loro verde"]
    nuevo_aves=[]
    arreglo_aves(aves)
    nuevo_aves
if __name__ == "__main__":
    main()