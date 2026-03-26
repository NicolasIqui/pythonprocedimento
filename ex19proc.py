def main():
    global n1, n2
    n1 = int(input("digite o primeiro numero: "))
    n2 = int(input("digite o segundo numero: "))
    calculomaiormenor()

    
def calculomaiormenor():
    if(n1>n2):
        print(f" {n1} e maior")
    elif(n2>n1):
        print(f" {n2} e maior")
    else:
        print("São iguais")

if __name__ == "__main__":
    main()