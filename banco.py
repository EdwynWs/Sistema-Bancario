import os
cont = 0
while True:
    print("\n1 - Depositar")
    print("2 - Sacar")
    print("3 - Visualizar Extrato")
    x = int(input("Escolha a opcao: "))
    if x == 1:
        deposito = int(input("Valor: "))
        if deposito > 0:
            cont+=deposito
        else:
            print("\nValor tem que ser positivo!!")
    elif x == 2:
        sacar = int(input("\nValor que deseja sacar: "))
        if sacar < cont:
            cont-=sacar
        else:
            print("Valor Indisponivel para saque!!")  
    elif x == 3:
        print(f"Valor do Saldo: R${cont}")
    os.system("pause")
    os.system("cls")
    if x < 0:
        print("Encerrando o Sistema...")
        break