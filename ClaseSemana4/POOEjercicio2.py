print("Ejercicio 2> Pasarela de pagos Ecopay")

class MetodoPago: 
    def __init__(self, titular: str, monto: float):
        self.titular= titular
        self._monto = 0.0
        self.establecer_monto(monto)

    def obtener_monto(self)-> float:
        return self._monto 
        
    def establecer_monto(self, monto:float):    
        if monto > 0:
            self._monto = monto
        else:
            print(f"ERROR el monto debe ser mayor a 0")
            self._monto = 0.0 

    def procesar_pago(self)-> str:
        return f"Procesando pago base de {self._monto} para {self.titular}"

class TarjetaCredito(MetodoPago):
    def __init__(self, titular: str, monto: float, numero_tarjeta: str):
        super().__init__(titular, monto)
        self.numero_tarjeta= numero_tarjeta

    def procesar_pago(self) -> str:
        total= self._monto * 1.03 
        return f"TARJETA DE CREDITO: TITULAR: {self.titular} | MONTO BASE: {self._monto} | Comision Bancaria + Total: {total}"

class Criptomoneda(MetodoPago):
    def __init__(self, titular: str, monto: float, id: str):
        super().__init__(titular, monto)
        self.id = id

    def procesar_pago(self) -> str:
        total= self._monto * 0.55
        return f"Criptomoneda: TITULAR: {self.titular} | MONTO BASE: {self._monto} | Comision por pago en cripto + Total: {total}"

transacciones = [
    TarjetaCredito("Pedrito Perez", 405.2, "656813513351"),
    Criptomoneda("Karina Gonzalez", 500.3, "eus45dh2"),
    TarjetaCredito("Tomas Sanchez", 4088, "6841381355"),
    Criptomoneda("Karina Sanchez", -500.3, "eus45asdasdh2"),
]    

for pago in transacciones:
    print(f"{pago.procesar_pago()}")