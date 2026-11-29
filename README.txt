Laser Toolbox V1 – experimentelle Browserfassung
ZIP entpacken. Im Ordner einen lokalen Webserver starten: python -m http.server 8000
Dann http://localhost:8000 öffnen. Alternativ Dateien in ein separates GitHub-Pages-Repository hochladen.
Erster Start benötigt Internet (Pyodide und Python-Abhängigkeiten). Offline-Cache ist experimentell. Nicht direkt per Doppelklick öffnen.
SVG und natives LightBurn-Format sind vorgesehen. DXF benötigt im Original externe Programme und ist hier nicht enthalten.
Original Boxes.py von Florian Festi, GPL-3.0-or-later. Engine-Quellcode in engine.zip, Browserintegration in worker.js und bridge.py.
