n1=0
n2=0
resultado=0

def main():
    global n1, n2
    n1 = int(input("digite o primeiro numero: "))
    n2 = int(input("digite o segundo numero: "))
    calculo()



def calculo():
    if(n1>=n2):
        resultado=n1-n2
    else:
        resultado=n2-n1
    print(resultado)

if __name__ == "__main__":
    main()
