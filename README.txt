V9 TESTVERSION. Alle Dateien gemeinsam auf HTTPS/GitHub Pages bereitstellen. Keine Veröffentlichung vor Ergänzung der Betreiberangaben und Prüfung offener Lizenzfragen empfohlen. Offline-Cache erst nach vollständigem Online-Start unter aktivem Service Worker; ggf. zwei Online-Starts. Browser kann Cache entfernen. Nesting nutzt Bauteilgruppen und 0/90 Grad; SVG/PNG/JPEG je Platte, DXF/LBRN2 nur Originalanordnung. Keine Garantie optimaler Materialausnutzung. GitHub-Historie: alte index.html-Versionen können Fotos enthalten. Vor einer Historienumschreibung Backup erstellen und GitHub-Anleitung beachten: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository . Keine automatische Löschung. Quellcode: source.zip enthält Upstream und App; engine.zip unverändert aus V8. App ohne Build-Schritt. Vorschaubilder sind aus V8 übernommen; reproduzierbare Bilderstellung noch offen.

V10 TESTVERSION: replace all deployment files together, but preserve an existing gallery.json on subsequent updates. For photos use a fine-grained GitHub token scoped to the target repository with Contents read/write; select the Pages source branch (root directory required). Token is cleared after each operation. Gallery becomes public after Pages deployment. Do not publish personal/confidential images. Calibration: cut with no extra LightBurn offset; choose effective burn from the slot test or preferably the original BurnTest finger-joint test. Profile backup is JSON. ClosedBox schematic is not an exact CAD model; all other models use cutting previews. Python runtime unchanged. No live GitHub write or physical cut tested.

V11: compact interface, aligned settings, MaxRects nesting. Existing gallery.json on GitHub should be preserved when updating.

V12: oversized parts are shown on separate diagnostic plates; export blocked if any part exceeds usable area. 3D schematic for ClosedBox and OpenBox only. Preserve gallery.json when updating.

V13: preview-only colours, line widths, pan, zoom and fullscreen. SVG exports unchanged.

V14: fixed workspace, plate navigation, preview controls and fullscreen overlay.

V14.1: Mobile-only layout, fixed minimum preview height, compact controls and mobile navigation. Desktop layout unchanged.

CUTVION V15: based on V14.1. Theme and core UI language preferences are local. Generator metadata and some messages remain untranslated. DXF ASCII LINE/CIRCLE/ARC/LWPOLYLINE (including bulges); unsupported entities rejected. SVG basic geometry with explicit physical size; unsupported styles rejected. Each file is one nesting part. Import/mix always nests. Nested DXF export samples geometry at 0.1 mm intervals, rejects text/compound paths; SVG recommended for exact curves and LightBurn import. Native LBRN2 export not available for imported/nested files. Desktop file handlers and Android share target require installed compatible PWA, HTTPS and OS support. Browser/device integration not tested. Preserve gallery.json and existing images during update.

V16: CAD import uses bundled pure-Python ezdxf (lazy load). Native DXF entities retained for DXF-only sheets, blocks expanded. SVG preview/export is flattened for CAD imports; mixed CAD and SVG sheets cannot be exported as native DXF. Generator/SVG-only DXF export remains approximate. Busy indicator uses real stages, not percentages. Browser/Pyodide integration and mobile/desktop UI require testing.

V17: Direct DXF/SVG open button, explicit import mode, visible errors, automatic preview after successful import, unique Android share inbox entries and expanded MIME registration. Android share target registration requires supported installed PWA; reinstall may be necessary. Real-device testing pending.

V18: direct ASCII DXF import, original DXF retained for CAD export; extended CAD fallback. Android share registration accepts generic file types; real device verification pending.

V19: Schnittbreite und optionaler globaler Burn mit Checkbox; bestehende
V18-Passungswerte bleiben beim Update aktiv, sofern zuvor eingetragen.
Kalibrierung: 50-mm-Quadrat ohne Burn, X/Y messen, Kontrollquadrat mit
Korrektur, erneut messen. Grün gravieren, Schwarz schneiden; kein weiterer
Offset in LightBurn. 100-mm-Fingerzinken-Prüfpaare verwenden Boxes.py f/F.
Desktop: grosse Vorschau, scrollbare Seite, einklappbare Plattenparameter.
SVG-Generatorgruppen aus V18 bleiben erhalten; LightBurn-Gruppierung beim
Import ist nicht garantiert. Galerie-Datei bei Update nicht überschreiben,
falls bereits eigene Fotos hinterlegt sind.

V20 – Materialprofil im Kopf, deutsche Generatornamen (Originalübersetzung plus Ergänzungen), sprachabhängige Felder, sichtbarer Berechnungsstatus und Wiederanlauf der Engine. V19-Kalibrierung ist nun ausdrücklich in index.html eingebunden. Die Python-Geometrie und packParts bleiben unverändert. Fehlende Übersetzungen von Beschreibungen und Hilfetexten bleiben teilweise englisch. Abbruch beendet den Python-Worker; synchrones Nesting im Hauptthread ist nicht sofort unterbrechbar. Erster Engine-Start benötigt Internet. Android-Start und Browser-Integration müssen auf einem echten Gerät geprüft werden.

V21: Burn = Gesamtschnittbreite / 2, immer. Optionales Passungsübermass in mm reduziert das native FingerJoint-Spiel (relative Einheiten intern). Zapfen unverändert, Gegenkanten und Fingerlöcher enger. Alte Profile behalten Material und Schnittbreite; Passung deaktiviert bis neu kalibriert. Sonderverbindungen ohne FingerJoint werden nicht korrigiert. Kalibrierung mit f/F/h, Schwarz und Blau schneiden, Grün gravieren.

V21.1: Neue Materialprofile über Neues Profil starten mit 0.163 mm Gesamtschnittbreite (editierbar, Schritt 0.001 mm). Bestehende Profile und gespeicherte Einstellungen bleiben unverändert.
V23: lokale Materialbibliothek, 333 Kombinationen; Standard 0.163 mm; Kalibrierung und JSON-Backup erhalten. Basis V21.1 ohne GitHub-Materialtoken.

V24: Exportdateien werden vor dem Teilen vorbereitet. SVG/DXF werden als ZIP geteilt; ZIP mit allen Platten wählbar. DXF unterstützt zusammengesetzte Pfade und getrennte Konturen. Android/WhatsApp Praxistest erforderlich.

V25: Originaldateien direkt teilen; bei Ablehnung Download mit Wiederholbutton. ZIP bleibt optional. LightBurn bei erstmaliger Erstellung direkt zum Download angeboten. Kein Versandnachweis durch Web Share API.

V26: Flanschgenerator über Link im Kopf. Eigenständige Seite, lokal gespeicherter Entwurf, Nennmass-Exporte ohne Kerf. STEP AP214 mit analytischen Zylinder- und Planflächen, DXF LINE/ARC/CIRCLE. PDF enthält gerasterte Zeichnung. Bild teilen nach Vorbereitung; CAD-Dateien herunterladen. Kollisionsprüfung bei nichtkreisförmigen Konturen basiert auf abgetasteten Rändern, keine Fertigungsfreigabe. Browser/Android nicht praktisch geprüft. 
