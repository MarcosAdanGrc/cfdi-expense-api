import xml.etree.ElementTree as ET

arbol = ET.parse("ejemplos/factura1.xml")
raiz = arbol.getroot()
print(f"Folio: {raiz.attrib['Folio']} | Fecha: {raiz.attrib['Fecha']} | Subtotal: {raiz.attrib['SubTotal']} | Total: {raiz.attrib['Total']}")

agenda = {"x": "http://www.sat.gob.mx/cfd/4"}
emisor = raiz.find("x:Emisor", agenda)
print(emisor.attrib["Nombre"])
print(type(emisor))
print(raiz.tag)