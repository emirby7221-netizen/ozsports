import json
import os
import re
import time
import requests
from bs4 import BeautifulSoup

DOSYA = "data/programlar.json"
SEZON = "2026/2027"
HEADERS = {"User-Agent": "Mozilla/5.0"}

os.makedirs("data", exist_ok=True)

if os.path.exists(DOSYA):
    with open(DOSYA, "r", encoding="utf-8") as f:
        veri = json.load(f)
else:
    veri = {"programlar": []}

harita = {(p["sezon"], int(p["hafta"])): p for p in veri.get("programlar", [])}

def hafta_cek(sezon: str, hafta: int):
    slug = sezon.replace("/", "-")
     url = "https://" + "greysportstv.com" + "/spor-toto/" + slug + "/" + str(hafta)
    r = requests.get(url, headers=HEADERS, timeout=20)
    if r.status_code != 200:
        return None

    soup = BeautifulSoup(r.text, "html.parser")
    satirlar = soup.select("table tbody tr")
    if len(satirlar) < 15:
        return None

    maclar = []
    for tr in satirlar[:15]:
        hucreler = [td.get_text(" ", strip=True) for td in tr.find_all("td")]
        if len(hucreler) < 6:
            continue
        sira_rakam = re.sub(r"\D", "", hucreler[0])
        if not sira_rakam:
            continue
        maclar.append({
            "sira": int(sira_rakam),
            "mac": hucreler[1],
            "gun": hucreler[2],
            "saat": hucreler[3],
            "skor": hucreler[4] or "-",
            "sonuc": hucreler[5] or "-",
        })

    if len(maclar) != 15:
        return None

    metin = soup.get_text(" ", strip=True)
    kapanis_eslesme = re.search(r"Kapanış:\s*(\d{1,2}\s+\S+\s+\S+\s+\d{2}:\d{2})", metin)
    durum = "Oyunda" if any(m["sonuc"] == "-" for m in maclar) else "Sonuçlandı"

    return {
        "sezon": sezon,
        "hafta": hafta,
        "durum": durum,
        "kapanis": kapanis_eslesme.group(1) if kapanis_eslesme else "",
        "maclar": maclar,
    }

mevcut_haftalar = [h for (s, h) in harita if s == SEZON]
en_buyuk = max(mevcut_haftalar, default=24)
acik_haftalar = [h for (s, h), p in harita.items() if s == SEZON and p.get("durum") == "Oyunda"]
hedefler = sorted(set(acik_haftalar + list(range(max(1, en_buyuk - 1), en_buyuk + 4))))

for hafta in hedefler:
    try:
        kayit = hafta_cek(SEZON, hafta)
        if kayit:
            harita[(SEZON, hafta)] = kayit
            print(f"Güncellendi: {SEZON} - {hafta}. hafta ({kayit['durum']})")
    except Exception as hata:
        print(f"Atlandı ({hafta}): {hata}")
    time.sleep(0.4)

programlar = sorted(harita.values(), key=lambda x: (x["sezon"], int(x["hafta"])), reverse=True)
with open(DOSYA, "w", encoding="utf-8") as f:
    json.dump({"programlar": programlar}, f, ensure_ascii=False, indent=2)

print("Kaydedildi:", len(programlar), "hafta")
import json
import os
import re
import time
import requests
from bs4 import BeautifulSoup

DOSYA = "data/programlar.json"
SEZON = "2026/2027"
HEADERS = {"User-Agent": "Mozilla/5.0"}

os.makedirs("data", exist_ok=True)

if os.path.exists(DOSYA):
    with open(DOSYA, "r", encoding="utf-8") as f:
        veri = json.load(f)
else:
    veri = {"programlar": []}

harita = {(p["sezon"], int(p["hafta"])): p for p in veri.get("programlar", [])}

def hafta_cek(sezon: str, hafta: int):
    slug = sezon.replace("/", "-")
    url = f"https://greysportstv.com{slug}/{hafta}"
    r = requests.get(url, headers=HEADERS, timeout=20)
    if r.status_code != 200:
        return None

    soup = BeautifulSoup(r.text, "html.parser")
    satirlar = soup.select("table tbody tr")
    if len(satirlar) < 15:
        return None

    maclar = []
    for tr in satirlar[:15]:
        hucreler = [td.get_text(" ", strip=True) for td in tr.find_all("td")]
        if len(hucreler) < 6:
            continue
        sira_rakam = re.sub(r"\D", "", hucreler[0])
        if not sira_rakam:
            continue
        maclar.append({
            "sira": int(sira_rakam),
            "mac": hucreler[1],
            "gun": hucreler[2],
            "saat": hucreler[3],
            "skor": hucreler[4] or "-",
            "sonuc": hucreler[5] or "-",
        })

    if len(maclar) != 15:
        return None

    metin = soup.get_text(" ", strip=True)
    kapanis_eslesme = re.search(r"Kapanış:\s*(\d{1,2}\s+\S+\s+\S+\s+\d{2}:\d{2})", metin)
    durum = "Oyunda" if any(m["sonuc"] == "-" for m in maclar) else "Sonuçlandı"

    return {
        "sezon": sezon,
        "hafta": hafta,
        "durum": durum,
        "kapanis": kapanis_eslesme.group(1) if kapanis_eslesme else "",
        "maclar": maclar,
    }

mevcut_haftalar = [h for (s, h) in harita if s == SEZON]
en_buyuk = max(mevcut_haftalar, default=24)
acik_haftalar = [h for (s, h), p in harita.items() if s == SEZON and p.get("durum") == "Oyunda"]
hedefler = sorted(set(acik_haftalar + list(range(max(1, en_buyuk - 1), en_buyuk + 4))))

for hafta in hedefler:
    try:
        kayit = hafta_cek(SEZON, hafta)
        if kayit:
            harita[(SEZON, hafta)] = kayit
            print(f"Güncellendi: {SEZON} - {hafta}. hafta ({kayit['durum']})")
    except Exception as hata:
        print(f"Atlandı ({hafta}): {hata}")
    time.sleep(0.4)

programlar = sorted(harita.values(), key=lambda x: (x["sezon"], int(x["hafta"])), reverse=True)
with open(DOSYA, "w", encoding="utf-8") as f:
    json.dump({"programlar": programlar}, f, ensure_ascii=False, indent=2)

print("Kaydedildi:", len(programlar), "hafta")
