# Birden çok kaynaktan gelen XMLTV dosyalarını tek dosyada birleştirir.
# Bir kanal birden çok kaynakta varsa, listede önce yazılan kaynağın programları kullanılır.
import sys
import xml.etree.ElementTree as ET

kanallar = {}
dolu = set()
programlar = []

for yol in sys.argv[1:]:
    try:
        kok = ET.parse(yol).getroot()
    except Exception as e:
        print("Atlandı:", yol, e, file=sys.stderr)
        continue
    bu = {}
    for p in kok.findall("programme"):
        bu.setdefault(p.get("channel"), []).append(p)
    for k in kok.findall("channel"):
        kanallar.setdefault(k.get("id"), k)
    for kid, liste in bu.items():
        if kid in dolu:
            continue
        dolu.add(kid)
        programlar.extend(liste)

if not programlar:
    print("Hiçbir kaynaktan program alınamadı.", file=sys.stderr)
    sys.exit(1)

cikis = ET.Element("tv", {"generator-info-name": "akista"})
for k in kanallar.values():
    cikis.append(k)
for p in programlar:
    cikis.append(p)
ET.ElementTree(cikis).write(sys.stdout.buffer, encoding="utf-8", xml_declaration=True)
