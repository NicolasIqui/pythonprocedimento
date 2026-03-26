def main():
#declarar
    global n1,n2,n3,n4
    organizarnumeros()

#inicio

def organizarnumeros():
    global n1,n2,n3,n4
    n1=float(input("digite o primeiro numero"))
    n2=float(input("digite o segundo numero"))
    n3=float(input("digite o terceiro numero"))
    n4=float(input("digite o quarto numero"))
    if(n4<n1):
        print(n4,n1,n2,n3,)
    elif(n4<n2):    
        print(n1,n4,n2,n3)
    elif(n4<n3):
        print(n1,n2,n4,n3)
    else:
        print(n1,n2,n3,n4)        
                
if __name__ == "__main__":
    main()