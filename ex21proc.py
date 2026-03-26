#declarar
def main():
    verificarAprovacao()
def verificarAprovacao():
    calcularmedia()
    if(media>=6):
        print("aprovado")
    elif(media>=3):
        print("exame")
    else:
        print("retido")   
def calcularmedia():
    global n1
    global n2
    global n3
    global n4
    global media
    n1=float(input("digite a primeira nota"))
    n2=float(input("digite a segunda nota"))
    n3=float(input("digite a terceira nota"))
    n4=float(input("digite a quarta nota"))
    media=(n1+n2+n3+n4)/4
  
if __name__ == "__main__":
    main()