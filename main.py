# factura = {
#     "folio" : "A09FU0DUF90AS",
#     "proveedor" : "Corona",
#     "fecha" : "2026-12-09",
#     "subtotal" : 1000
# }
# factura["pagada"] = False
# def calcular_iva(subtotal):
#     calc_iva = subtotal * 0.16
#     return calc_iva
# def calcular_total(subtotal):
#     iva = subtotal * 0.16
#     return subtotal + iva
# resultado = calcular_total(factura["subtotal"])
# c_iva = calcular_iva(factura["subtotal"])
# print(c_iva)
# print(resultado)
# print(factura["proveedor"])

nombres = ["Ana","Luis","Sofia"]

for nombre in nombres:
    print(f"Hola {nombre}")
