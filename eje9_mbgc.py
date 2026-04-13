# RETROALIMENTACION 2
# Mónica García


# SOLUCION 1
#cesta = input('Introduce los productos de la cesta de la compra separados por comas: ')
#print(cesta.replace(',', '\n'))

# SOLUCION 2
cesta = input('Introduce los productos de la cesta de la compra separados por comas: ')
print('\n'.join(cesta.split(',')))