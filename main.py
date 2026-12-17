facturas = {
    "folio" : "A240R029",
    "proveedor" : "Corona",
    "fecha" : "2026-12-09",
    "subtotal" : 2500
}
factura["pagada"] = False
def calcular_iva(subtotal):
    calc_iva = subtotal * 0.16
    return calc_iva
def calcular_total(subtotal):
    iva = subtotal * 0.16
    return subtotal + iva
resultado = calcular_total(factura["subtotal"])
c_iva = calcular_iva(factura["subtotal"])
print(c_iva)
print(resultado)
print(factura["proveedor"])
facturas["pagada"] = False

def calcular_iva(subtotal):
    iva = subtotal * 0.16
    return iva

def calcular_total(subtotal):
    total = subtotal + calcular_iva(subtotal)
    return total 

total_iva = calcular_iva(facturas["subtotal"])
suma_total = calcular_total(facturas["subtotal"])

print(f"El iva es de {total_iva} | El total es de {suma_total}")
