from leer_factura import leer_factura

rutas = [
    "ejemplos/factura1.xml",
    "ejemplos/factura2.xml",
    "ejemplos/factura3.xml"
]

total_general = 0

for ruta in rutas:
    factura = leer_factura(ruta)
    total_general = total_general + factura['total']
    print(f"Folio {factura['folio']} - Nombre {factura['nombre']} - Fecha {factura['fecha']} - SubTotal {factura['subtotal']} - Total {factura['total']}")
print(f"Total general: {total_general}")
print(f"Facturas procesadas: {len(rutas)}")