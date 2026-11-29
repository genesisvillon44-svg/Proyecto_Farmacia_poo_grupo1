# Proyecto Final POO - Paralelo Vespertino (GIG-S-VE-3-5) - Grupo 1: Farmacia
# Integrantes:
# Borbor Villao Danna Mallerly
# Villon Arteaga Genesis Dayana 


class Medicamento:
    """Clase base: representa un medicamento genérico de la farmacia."""

    def __init__(self, nombre, laboratorio, precio_base, stock):
        self.__nombre = None
        self.__laboratorio = None
        self.__precio_base = None
        self.__stock = None
        # Se asignan con las propiedades para que se validen
        self.nombre = nombre
        self.laboratorio = laboratorio
        self.precio_base = precio_base
        self.stock = stock

    # ---------- Encapsulamiento (@property) ----------
    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("El nombre del medicamento no puede estar vacío.")
        self.__nombre = str(valor).strip()

    @property
    def laboratorio(self):
        return self.__laboratorio

    @laboratorio.setter
    def laboratorio(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("El laboratorio no puede estar vacío.")
        self.__laboratorio = str(valor).strip()

    @property
    def precio_base(self):
        return self.__precio_base

    @precio_base.setter
    def precio_base(self, valor):
        if valor <= 0:
            raise ValueError("El precio base debe ser mayor a 0.")
        self.__precio_base = valor

    @property
    def stock(self):
        return self.__stock

    @stock.setter
    def stock(self, valor):
        if valor < 0:
            raise ValueError("El stock no puede ser negativo.")
        self.__stock = valor

    # ---------- Métodos que las subclases sobrescriben ----------
    def calcular_precio_final(self):
        """Precio unitario final. Cada subclase lo calcula distinto."""
        return self.precio_base

    def validar_venta(self, cantidad, receta=False, cedula_paciente=None):
        """Devuelve (se_puede_vender, mensaje). Reglas básicas de la base."""
        if cantidad <= 0:
            return False, "La cantidad debe ser mayor a 0."
        if cantidad > self.stock:
            return False, f"Stock insuficiente (disponible: {self.stock})."
        return True, "Venta válida."

    def descripcion(self):
        return (f"{self.nombre} | Laboratorio: {self.laboratorio} | "
                f"Precio final: ${self.calcular_precio_final():.2f} | "
                f"Stock: {self.stock}")

    # ---------- Método común (no se sobrescribe) ----------
    def vender(self, cantidad, receta=False, cedula_paciente=None):
        """Usa validar_venta() de forma polimórfica y descuenta el stock."""
        valido, mensaje = self.validar_venta(cantidad, receta, cedula_paciente)
        if not valido:
            return f"VENTA RECHAZADA de {self.nombre}: {mensaje}"
        self.stock -= cantidad
        total = self.calcular_precio_final() * cantidad
        return (f"VENTA EXITOSA: {cantidad} x {self.nombre} "
                f"= ${total:.2f} (stock restante: {self.stock})")

if __name__ == "__main__":
    m = Medicamento("Medicamento base", "Laboratorio X", 4.00, 20)
    print(m.descripcion())
    print(m.vender(3))
    print(m.vender(50))
