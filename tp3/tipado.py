# =============================================================
# 1) Ligadura dinámica de tipos
# =============================================================

x = 10
print(f"x = {x!r:<20} tipo = {type(x).__name__}")

x = 3.14
print(f"x = {x!r:<20} tipo = {type(x).__name__}")

x = "hola"
print(f"x = {x!r:<20} tipo = {type(x).__name__}")

x = [1, 2, 3]
print(f"x = {x!r:<20} tipo = {type(x).__name__}")

print("-" * 60)

# =============================================================
# 2) Tipado fuerte
# =============================================================

edad = 25
texto = "Tengo "

try:
    mensaje = texto + edad           # <-- operación inválida
    print(mensaje)
except TypeError as e:
    print(f"TypeError capturado: {e}")

print("-" * 60)

# =============================================================
# 3) Solución: conversión EXPLÍCITA
# =============================================================

mensaje = texto + str(edad)
print(f"Concatenación OK: {mensaje}")

numero_str = "17"
total = edad + int(numero_str)
print(f"Suma numérica OK: {edad} + {numero_str} -> {total}")
