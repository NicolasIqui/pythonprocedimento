import math
def main():
    global a
    global b
    global c
    global x1
    global x2
    global delta
    #inicio
    verificardelta()
def calculardelta():
    global a
    global b
    global c
    a=float(input("digite  o valor de a"))
    b=float(input("digite  o valor de b"))
    c=float(input("digite  o valor de c"))
    global delta
    delta=b*b-(4*a*c)
def calcular2raizes():
    global x1
    global x2
    x1=(-b+math.sqrt(delta))/(2*a)
    x2=(-b-math.sqrt(delta))/(2*a)
    print("x1 =" ,x1)
    print("x2 =" ,x2)
def calcular1raiz():
    global x1
    x1=(-b)/(2*a)
    print("x1 =" ,x1)
def verificardelta():
    calculardelta()
    if(delta>0):
        calcular2raizes() 
    elif(delta<0):
        print("nao existe  raizes reais")
    else:
        calcular1raiz()

if __name__ == "__main__":
    main()