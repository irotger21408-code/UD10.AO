import os
import random
import re
import urllib.request
from urllib.parse import parse_qs
from http.server import BaseHTTPRequestHandler, HTTPServer
from abc import ABC, abstractmethod

# 1. LLISTES I NÚMEROS ALEATORIS: Simulador de Loteria
def app_loteria():
    print("\n--- 1. SIMULADOR DE LOTERIA ---")
    bitllet = []
    while len(bitllet) < 6:
        try:
            n = int(input(f"Número {len(bitllet)+1} (1-49): "))
            if 1 <= n <= 49 and n not in bitllet:
                bitllet.append(n)
            else:
                print("Número invàlid o repetit.")
        except ValueError:
            print("Introdueix un número enter.")
    # Generem 6 números aleatoris sense repetits amb random.sample
    guanyadora = sorted(random.sample(range(1, 50), 6))
    encerts = [n for n in bitllet if n in guanyadora]
    print(f"El teu bitllet: {sorted(bitllet)}\nGuanyadora: {guanyadora}\nEncerts ({len(encerts)}): {encerts}")

# 2. FITXERS: Gestor d'Inventari de Videojocs (Crear, Llegir, Actualitzar, Esborrar)
def app_fitxers():
    fitxer = "jocs.txt"
    while True:
        print("\n--- 2. GESTOR DE VIDEOJOCS ---")
        op = input("1.Afegir | 2.Veure | 3.Completar | 4.Esborrar 1 | 5.Esborrar tot | 0.Tornar: ")
        if op == "1":
            with open(fitxer, "a", encoding="utf-8") as f:
                f.write(f"{input('Títol: ')};{input('Plataforma: ')};Pendent\n")
        elif op == "2":
            if os.path.exists(fitxer):
                with open(fitxer, "r", encoding="utf-8") as f:
                    for i, l in enumerate(f, 1):
                        t, p, e = l.strip().split(";")
                        print(f"{i}. {t} ({p}) - [{e}]")
            else:
                print("Fitxer buit.")
        elif op == "3" and os.path.exists(fitxer):
            with open(fitxer, "r", encoding="utf-8") as f: linies = f.readlines()
            idx = int(input("Núm. joc completat: ")) - 1
            if 0 <= idx < len(linies):
                parts = linies[idx].strip().split(";")
                parts[2] = "Completat"
                linies[idx] = ";".join(parts) + "\n"
                with open(fitxer, "w", encoding="utf-8") as f: f.writelines(linies)
        elif op == "4" and os.path.exists(fitxer):
            with open(fitxer, "r", encoding="utf-8") as f: linies = f.readlines()
            idx = int(input("Núm. joc a esborrar: ")) - 1
            if 0 <= idx < len(linies):
                linies.pop(idx)
                with open(fitxer, "w", encoding="utf-8") as f: f.writelines(linies)
        elif op == "5" and os.path.exists(fitxer):
            os.remove(fitxer)
            print("Fitxer esborrat.")
        elif op == "0":
            break

# 3. JOC: Enfonsar la Flota (10 caselles, 3 vaixells, 6 trets)
def app_joc():
    print("\n--- 3. ENFONSAR LA FLOTA ---")
    tauler = ["~"] * 10
    vaixells = random.sample(range(10), 3)
    trets, enfonsats = 6, 0
    while trets > 0 and enfonsats < 3:
        print("Tauler:", " ".join(tauler), f"| Trets: {trets} | Enfonsats: {enfonsats}/3")
        try:
            pos = int(input("Dispara (1-10): ")) - 1
            if 0 <= pos <= 9 and tauler[pos] == "~":
                trets -= 1
                if pos in vaixells:
                    print("TOCAT I ENFONSAT!"); tauler[pos] = "X"; enfonsats += 1
                else:
                    print("Aigua..."); tauler[pos] = "O"
        except ValueError:
            pass
    print("VICTÒRIA!" if enfonsats == 3 else f"DERROTA! Eren a {[v+1 for v in vaixells]}")

# 4. POO: Taller Mecànic (Classe abstracta, Herència i Polimorfisme)
class Vehicle(ABC):
    def __init__(self, mat, marca, km):
        self.mat, self.marca, self.km = mat, marca, km
    @abstractmethod
    def cost_revisio(self): pass
    def fitxa(self):
        print(f"[{self.mat}] {self.marca} ({self.km}km) -> Revisió: {self.cost_revisio()}€")

class Cotxe(Vehicle):
    def __init__(self, mat, marca, km, portes):
        super().__init__(mat, marca, km)
        self.portes = portes
    def cost_revisio(self): return 120 + (self.km // 10000) * 15

class Moto(Vehicle):
    def __init__(self, mat, marca, km, cc):
        super().__init__(mat, marca, km)
        self.cc = cc
    def cost_revisio(self): return 75 + (25 if self.cc > 500 else 0)

def app_objectes():
    print("\n--- 4. TALLER MECÀNIC (POO) ---")
    taller = [Cotxe("1234-LPN", "Seat Ibiza", 80000, 5), Moto("5678-MTR", "Yamaha MT07", 20000, 689)]
    for v in taller: v.fitxa() # Polimorfisme

# 5. WEB SCRAPING I ANÀLISI DE DADES: Extractor de Titulars
def app_scraping():
    print("\n--- 5. EXTRACTOR DE TITULARS WEB ---")
    url = input("URL (Enter per VilaWeb): ").strip() or "https://vilaweb.cat"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        html = urllib.request.urlopen(req, timeout=5).read().decode("utf-8", errors="ignore")
        titulars = [re.sub(r"<[^>]+>", "", t).strip() for t in re.findall(r"<h[23][^>]*>(.*?)</h[23]>", html, re.DOTALL)]
        titulars = [t for t in titulars if len(t) > 15]
        for i, t in enumerate(titulars[:5], 1): print(f"{i}. {t}")
        # Recompte de paraules clau (>5 lletres)
        paraules = [p.strip(".,:;\"'()") for p in " ".join(titulars).lower().split() if len(p) > 5]
        freq = {p: paraules.count(p) for p in set(paraules)}
        print("Top paraules:", sorted(freq.items(), key=lambda x: x[1], reverse=True)[:5])
    except Exception as e:
        print("Error de connexió:", e)

# 6. SERVEI WEB: Portal de Cales de Menorca
cales = [{"nom": "Cala Macarella", "opinio": "Aigua cristal·lina!"}]

class WebCales(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        items = "".join(f"<li><b>{c['nom']}:</b> {c['opinio']}</li>" for c in cales)
        html = f"""<html><body style='font-family:sans-serif;max-width:500px;margin:auto'>
        <h2>Portal de Cales</h2><form method='POST'>
        <input name='nom' placeholder='Cala' required> <input name='opinio' placeholder='Opinió' required>
        <button>Enviar</button></form><ul>{items}</ul></body></html>"""
        self.wfile.write(html.encode("utf-8"))
    def do_POST(self):
        dades = parse_qs(self.rfile.read(int(self.headers["Content-Length"])).decode("utf-8"))
        cales.append({"nom": dades.get("nom", [""])[0], "opinio": dades.get("opinio", [""])[0]})
        self.send_response(303); self.send_header("Location", "/"); self.end_headers()
    def log_message(self, *args): pass

def app_servei_web():
    srv = HTTPServer(("127.0.0.1", 8000), WebCales)
    print("\n--- 6. SERVEI WEB ACTIU a http://127.0.0.1:8000 (Prem Ctrl+C per sortir) ---")
    try: srv.serve_forever()
    except KeyboardInterrupt: srv.server_close(); print("\nServidor aturat.")

# PROGRAMA PRINCIPAL
def menu_principal():
    ops = {"1": app_loteria, "2": app_fitxers, "3": app_joc, "4": app_objectes, "5": app_scraping, "6": app_servei_web}
    while True:
        print("\n=== PROJECTE PYTHON (1:Loteria | 2:Fitxers | 3:Joc | 4:POO | 5:Scraping | 6:Web | 0:Sortir) ===")
        op = input("Tria opció: ").strip()
        if op == "0": break
        elif op in ops: ops[op]()
        else: print("Opció no vàlida.")

if __name__ == "__main__":
    menu_principal()
