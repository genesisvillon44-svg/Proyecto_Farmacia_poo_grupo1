# Proyecto Final POO - Paralelo Vespertino (GIG-S-VE-3-5) - Grupo 1: Farmacia
# Integrantes:
# Borbor Villao Danna Mallerly
# Villon Arteaga Genesis Dayana 

from medicamento import Medicamento


class Generico(Medicamento):
    """Medicamento genérico: más barato, sin receta, hasta 10 unidades por venta."""

    LIMITE_UNIDADES = 10

    def __init__(self, nombre, laboratorio, precio_base, stock,
                 principio_activo, descuento=0.30):
        super().__init__(nombre, laboratorio, precio_base, stock)
        self.__principio_activo = None
        self.__descuento = None
        self.principio_activo = principio_activo
        self.descuento = descuento

    @property
    def principio_activo(self):
        return self.__principio_activo

    @principio_activo.setter
    def principio_activo(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("El principio activo no puede estar vacío.")
        self.__principio_activo = str(valor).strip()

    @property
    def descuento(self):
        return self.__descuento

    @descuento.setter
    def descuento(self, valor):
        if not 0 <= valor < 1:
            raise ValueError("El descuento debe estar entre 0 y 1 (ej. 0.30).")
        self.__descuento = valor

    # ---------- Overrides ----------
    def calcular_precio_final(self):
        return self.precio_base * (1 - self.descuento)

    def validar_venta(self, cantidad, receta=False, cedula_paciente=None):
        valido, mensaje = super().validar_venta(cantidad, receta, cedula_paciente)
        if not valido:
            return valido, mensaje
        if cantidad > self.LIMITE_UNIDADES:
            return False, f"Un genérico permite máximo {self.LIMITE_UNIDADES} unidades por venta."
        return True, "Venta de genérico válida (no requiere receta)."

    def descripcion(self):
        return (f"[GENÉRICO] {super().descripcion()} | "
                f"Principio activo: {self.principio_activo} | "
                f"Descuento: {self.descuento * 100:.0f}%")
