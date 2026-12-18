import xml.etree.ElementTree as ET
from calculo import calcular_iva, calcular_total 

def leer_factura(ruta):
    arbol = ET.parse(ruta)
    raiz = arbol.getroot()
    ns = {"cfdi": "http://www.sat.gob.mx/cfd/4"}
    emisor = raiz.find("cfdi:Emisor",ns)
    return {
        "nombre" : emisor.attrib["Nombre"],
        "folio" : raiz.attrib["Folio"],
        "fecha" : raiz.attrib["Fecha"],
        "subtotal" : float(raiz.attrib["SubTotal"]),
        "total" : float(raiz.attrib["Total"])
        }

if __name__ == "__main__":
    factura = leer_factura("ejemplos/factura1.xml")
    print(factura)
    print(calcular_total(factura["subtotal"]) == factura["total"])
    print(f"TOTAL: {calcular_total(factura['subtotal'])}")
    print(f"IVA: {calcular_iva(factura['subtotal'])}")
    print(factura)
