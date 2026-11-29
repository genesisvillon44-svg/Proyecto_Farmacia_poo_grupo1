# Proyecto Final POO - Paralelo Vespertino (GIG-S-VE-3-5) - Grupo 1: Farmacia
# Integrantes:
# Borbor Villao Danna Mallerly
# Villon Arteaga Genesis Dayana 

from medicamento import Medicamento


class Controlado(Medicamento):
    """Medicamento controlado: exige receta y cédula del paciente,
    máximo 2 unidades por venta y deja un registro de cada venta."""

    LIMITE_UNIDADES = 2

    def __init__(self, nombre, laboratorio, precio_base, stock,
                 nivel_control, recargo_control=0.10):
        super().__init__(nombre, laboratorio, precio_base, stock)
        self.__nivel_control = None
        self.__recargo_control = None
        self.__registro_ventas = []  # historial de ventas controladas
        self.nivel_control = nivel_control
        self.recargo_control = recargo_control

    @property
    def nivel_control(self):
        return self.__nivel_control

    @nivel_control.setter
    def nivel_control(self, valor):
        if valor not in ("I", "II", "III"):
            raise ValueError("El nivel de control debe ser 'I', 'II' o 'III'.")
        self.__nivel_control = valor

    @property
    def recargo_control(self):
        return self.__recargo_control

    @recargo_control.setter
    def recargo_control(self, valor):
        if valor < 0:
            raise ValueError("El recargo no puede ser negativo.")
        self.__recargo_control = valor

    @property
    def registro_ventas(self):
        return list(self.__registro_ventas)  # copia: no se modifica desde afuera

    # ---------- Overrides ----------
    def calcular_precio_final(self):
        return self.precio_base * (1 + self.recargo_control)

    def validar_venta(self, cantidad, receta=False, cedula_paciente=None):
        valido, mensaje = super().validar_venta(cantidad, receta, cedula_paciente)
        if not valido:
            return valido, mensaje
        if not receta:
            return False, "Medicamento controlado: requiere receta médica."
        if not cedula_paciente:
            return False, "Medicamento controlado: se debe registrar la cédula del paciente."
        if cantidad > self.LIMITE_UNIDADES:
            return False, f"Un controlado permite máximo {self.LIMITE_UNIDADES} unidades por venta."
        # Si todo está bien, se deja constancia de la venta
        self.__registro_ventas.append((cedula_paciente, cantidad))
        return True, "Venta de controlado válida (receta y cédula registradas)."

    def descripcion(self):
        return (f"[CONTROLADO] {super().descripcion()} | "
                f"Nivel de control: {self.nivel_control} | "
                f"Recargo: {self.recargo_control * 100:.0f}%")
