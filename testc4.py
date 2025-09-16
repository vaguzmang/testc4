

def DepositarDinero(Deposito):
    Deposito=float(input("indica el valor a depositar"))
    SaldoGlobal=SaldoGlobal+Deposito
    return Deposito

def ConsultarSaldo(SaldoGlobal):
    return SaldoGlobal

def RetirarDinero(Retiro):
    Retiro=float(input("Indica el valor a retirar"))
    return Retiro

def mensajeError(msg):
    print("\n >>>", msg)
    input("Presione cualquier letra para continuar.")
    print("")


   
print("\n--- MENÚ ---")
print(f"1. Consultar Saldo ")
print(f"2. Depositar dinero ")
print(f"3. Retirar dinero ")
print(f"4. Salir ")
    
SaldoGlobal=100000
Deposito=0
Retiro=0 
eleccion=0  
while eleccion >= 0 and eleccion <=4: 
    eleccion = int(input("\nSeleccione una opción: "))

    if eleccion == 1:
        Saldo=SaldoGlobal
        print(f"Su saldo disponible es {Saldo}")  
        
    if eleccion == 2: 
        Deposito=(float(input("Indica El valor a Depositar: ")))
        SaldoGlobal=SaldoGlobal+Deposito
        print(f"Tu nuevo saldo es {SaldoGlobal}")
    if eleccion == 3:
        Retiro=float(input("indica el valor a retirar: "))
        SaldoGlobal=SaldoGlobal-Retiro
        print(f"Su nuevo saldo es {SaldoGlobal}")
    if eleccion == 4:
        print("Saliendo del menú...")
        break
else:
    print("indique una opcion valida")
    
print("Su saldo final en la cuenta es :")
print (ConsultarSaldo(SaldoGlobal))
