original = [10, 20, 30]
copia_alias = original        
copia_real = original.copy()  

print(f"original    = {original}    id={id(original)}")
print(f"copia_alias = {copia_alias} id={id(copia_alias)}")
print(f"copia_real  = {copia_real}  id={id(copia_real)}")

original.append(99)
print("-" * 60)

print(f"original    = {original}    id={id(original)}")
print(f"copia_alias = {copia_alias} id={id(copia_alias)}")
print(f"copia_real  = {copia_real}  id={id(copia_real)}")

# ¿Cuál se vio afectada y por qué?
#
# Se vio afectada 'copia_alias'. Al escribir `copia_alias = original` NO se creó
# un objeto nuevo: ambos nombres quedaron apuntando al MISMO objeto lista en
# memoria (mismo id). Por eso, al mutar la lista con append(99) a través del
# nombre 'original', el cambio también es visible desde 'copia_alias'. Esto es
# el fenómeno de aliasing.
#
# 'copia_real' NO se vio afectada porque list.copy() crea un objeto lista nuevo
# (id distinto) con los mismos elementos. Modificar el objeto original no afecta
# a esa copia independiente.
