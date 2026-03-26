def main():
    ler_valores()
    #inicio

def ler_valores():
    
    nv=int(input("digite a quantidade de voltas"))
    tempd=int(input("digite o tempo entre as voltas"))
    excir=int(input("digite o tamanho do circuito"))
    calculovelocidadene(nv,tempd,excir)


def calculovelocidadene(nv,tempd,excir):
    velocidademe=(nv*excir*60)/(1000*tempd)
    print(velocidademe) 

if __name__ == "__main__":
    main()