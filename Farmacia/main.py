# Proyecto Final POO - Paralelo Vespertino (GIG-S-VE-3-5) - Grupo 1: Farmacia
# Integrantes:
# Borbor Villao Danna Mallerly
# Villon Arteaga Genesis Dayana 


from generico import Generico
from demarca import DeMarca
from controlado import Controlado


def separador(titulo):
    print("\n" + "=" * 70)
    print(titulo)
    print("=" * 70)


# ---------- 1. Creación de objetos ----------
separador("1. CREACIÓN DE OBJETOS")
paracetamol = Generico("Paracetamol 500mg", "Genfar", 2.00, 50, "Paracetamol")
ibuprofeno = Generico("Ibuprofeno 400mg", "MK", 3.00, 40, "Ibuprofeno")
panadol = DeMarca("Panadol 500mg", "GSK", 2.00, 30, "Panadol")
advil = DeMarca("Advil 400mg", "Pfizer", 3.50, 25, "Advil", recargo_marca=0.30)
alprazolam = Controlado("Alprazolam 0.5mg", "Pfizer", 5.00, 10, "II")
morfina = Controlado("Morfina 10mg", "Roche", 12.00, 5, "I", recargo_control=0.15)

# Lista con objetos de distintas subclases (base del polimorfismo)
inventario = [paracetamol, ibuprofeno, panadol, advil, alprazolam, morfina]
print("Se crearon", len(inventario), "medicamentos.")

# ---------- 2. Polimorfismo: descripcion() y calcular_precio_final() ----------
separador("2. POLIMORFISMO: descripcion() y precio final por tipo")
for med in inventario:
    print(med.descripcion())

# ---------- 3. Polimorfismo: validar_venta() ----------
separador("3. POLIMORFISMO: ventas con reglas distintas")
print(paracetamol.vender(5))                      # válida
print(paracetamol.vender(15))                     # excede límite de genérico (10)
print(panadol.vender(3))                          # válida  
print(panadol.vender(8))                          # excede límite de marca (5)
print(alprazolam.vender(1))                       # sin receta -> rechazada
print(alprazolam.vender(1, receta=True))          # sin cédula -> rechazada
print(alprazolam.vender(3, receta=True, cedula_paciente="1712345678"))  # excede 2
print(alprazolam.vender(2, receta=True, cedula_paciente="1712345678"))  # válida

# ---------- 4. Misma venta en todas las subclases (polimorfismo puro) ----------
separador("4. MISMA ORDEN A TODOS: validar_venta(1) sin receta")
for med in inventario:
    valido, mensaje = med.validar_venta(1)
    print(f"{med.nombre:<20} -> {'OK' if valido else 'NO'}: {mensaje}")

# ---------- 5. Encapsulamiento ----------
separador("5. ENCAPSULAMIENTO: validaciones en los setters")
try:
    paracetamol.precio_base = -5
except ValueError as error:
    print("Error capturado:", error)

try:
    morfina.nivel_control = "X"
except ValueError as error:
    print("Error capturado:", error)

print("Registro de ventas de Alprazolam:", alprazolam.registro_ventas)

# ---------- 6. Stock final ----------
separador("6. STOCK FINAL")
for med in inventario:
    print(f"{med.nombre:<20} stock: {med.stock}") 


