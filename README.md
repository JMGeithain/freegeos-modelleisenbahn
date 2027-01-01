# Modelleisenbahn für FreeGEOS

> **Version 1.1.2** (28. Dezember 2026): Info-Fenster um die Zeile „Programmiert mit Hilfe von KI (Muse, ChatGPT und Claude)“ ergänzt; sonst unverändert. Von Johannes auf seinem System erprobt („Es funktioniert alles“, 29. Dezember 2026).

Gleispläne für die Modelleisenbahn entwerfen – unter FreeGEOS (PC/GEOS 2.x und
neuer). Modelleisenbahn enthält die Werkzeuge, Menüs und Leisten von GeoDraw und
dazu das Menü und die Leiste **Anlage**.

![Modelleisenbahn in FreeGEOS](bilder/bildschirm.png)

[Ovale](bilder/ovale.png) · [Gleisstücke](bilder/gleise.png) · [neue Weichen in 1.1](bilder/gleise-1.1.png) · [Gebäude und Landschaft](bilder/gebaeude.png) ·
[Symbole](icon/vorschau.png) – diese Bilder sind aus den Tabellen des Programms
berechnet.

> **Stand:** Version 1.1.2 mit 19 Gleissystemen (`.goh`-nach-`.goc`-Umbau
> aus 1.1.1 auf den Stand 1.1 übertragen, Muster Notensatz 2.0.1, Verhalten unverändert;
> Architektur in `ARCHITEKTUR.md`). Version 1.1 mit 19 Gleissystemen. Die sechs neuen Systeme sind
> nachgerechnet (Kreise, Ovale mit und ohne Ausweichgleis, Weichenverbindungen), und im
> laufenden FreeGEOS (Basebox, NC-Fassung, 27.12.2026) erprobt: Ovale mit Ausweichgleis in allen
> sechs Systemen, Kreuzung ansetzen, Stückliste, Speichern und Öffnen, dazu ein Plan aus
> Version 1.0. Die EC-Fassung 1.1 ist gebaut, aber nicht erprobt. Version 1.0 wurde in
> FreeGEOS 6.0 Beta 1 (Basebox) erprobt: Ovale in H0 und N, Gleise ansetzen, verschieben
> und drehen, Flexgleis, Platte, Gebäude, Maß, Stückliste, Rückgängig, Speichern, Öffnen,
> Maßstabwechsel und Druck als PDF. Gleispläne aus 1.0 lassen sich weiter öffnen; ältere
> Fassungen zählen Gleise der neuen Systeme nicht mit.

## Installation

`MOBAHN.GEO` (oder für das EC-System `MOBAHNEC.GEO`) aus dem Ordner `fertig` in
den Ordner `WORLD` der FreeGEOS-Installation kopieren, die Hilfe
`MOBAHNH.000` aus `fertig` nach `USERDATA\HELP` (F1 bzw. Fragezeichen
öffnet sie). Nur eine Fassung mit demselben Token in `WORLD` liegen lassen.

## Spurweiten und Gleissysteme

| Spur | Schienenabstand | Maßstab | Gleise |
|---|---|---|---|
| Z | 6,5 mm | 1:220 | Märklin mini-club, Rokuhan |
| N | 9 mm | 1:160 | Fleischmann piccolo, Minitrix |
| TT | 12 mm | 1:120 | Tillig Modellgleis |
| H0 | 16,5 mm | 1:87 | Märklin C-Gleis, K-Gleis und M-Gleis, Piko A-Gleis, Roco Line, Roco geoLine, Fleischmann Profi-Gleis |
| H0e | 9 mm | 1:87 | Roco, Weichen von Tillig |
| H0m | 12 mm | 1:87 | Weichen von Tillig, sonst Flexgleis |
| S | 22,5 mm | 1:64 | freie Maße, kein Herstellersystem |
| 0 | 32 mm | 1:45 | Lenz |
| 1 | 45 mm | 1:32 | Märklin |
| G | 45 mm | 1:22,5 | Piko, LGB |

Mehrere Spurweiten auf einem Blatt sind möglich. Verbunden werden nur Gleise
derselben Spurweite. Andere Gleise lassen sich mit *Gleis nach Maß* eintippen.

## In fünf Schritten zum Gleisplan

1. **Spurweite** in der Leiste wählen.
2. **Platte** aufziehen oder *Platte nach Maß* (cm). Mehrere Platten ergeben
   L- und U-Formen.
3. *Anlage → Oval einsetzen* als Anfang – oder **Gleise …**: Stück wählen, ins
   Blatt klicken. An ein offenes Gleisende geklickt, rastet es dort ein.
   **Anfügen** setzt das gewählte Stück ohne Maus an das letzte Gleis.
4. **Flexgleis** von einem Gleisende zum anderen ziehen: Es schließt ohne Knick
   an. Die Statuszeile zeigt den Radius und warnt, wenn er zu eng ist.
5. **Gebäude …** setzen, dann **Stückliste …** ansehen und drucken.

## Menü und Leiste Anlage

| Befehl | Wirkung |
|---|---|
| Gleis | gewähltes Stück einsetzen; beim Ziehen bestimmt die Maus links/rechts bzw. die Richtung |
| Wenden | anderes Ende anschließen: Bogen links/rechts, Weiche von Spitze, Stamm oder Abzweig |
| Anfügen | Stück an das zuletzt gesetzte Gleis setzen |
| Flexgleis | Bogen oder Gerade frei ziehen, Lücken schließen |
| Gleis nach Maß | Gerade (mm) oder Bogen (Radius, Winkel) eintippen |
| Oval einsetzen | Kreis oder Oval, auf Wunsch mit Ausweichgleis |
| Platte | Anlagenplatte, immer ganz hinten |
| Gebäude und Landschaft | 63 Stücke in 6 Gruppen, Größe passend zur Spurweite |
| Maß | Maßlinie in cm |
| Stückliste und Prüfung | Artikelnummern mit Anzahl, Flexgleis, Streckenlänge, offene Gleisenden, Lücken, kleinster Radius; auf Wunsch ins Blatt |
| Steigung berechnen | Rampe und Gleiswendel |
| Maßstab der Zeichnung | 1:1 bis 1:50, rechnet auf Wunsch um |

Ein zweiter Klick auf das Werkzeug oder Esc führt zum Zeiger zurück.

**Leiste umbauen:** Gleis, Flexgleis, Platte, Gebäude, Maß und Stückliste sind
sechs eigene Werkzeuggruppen. Unter *Optionen → Werkzeugleisten einrichten*
lässt sich jede in eine andere Leiste oder in den schwebenden Werkzeugkasten
setzen. *Optionen → Einstellungen sichern* merkt sich die Anordnung.

**Gut zu wissen**

- 1:10 heißt: 10 cm Anlage sind 1 cm Papier. DIN A4 quer reicht für etwa
  3 × 2 m. 1:1 ergibt Schablonen in wirklicher Größe.
- Gleisenden gelten bis 2 mm Abstand als verbunden.
- Gleise sind gewöhnliche Gruppen: verschieben, drehen, spiegeln und kopieren
  wie in GeoDraw. Nur *Gruppierung aufheben* macht sie für das Programm
  unkenntlich.
- Ein Maßstabwechsel lässt sich nicht mit *Rückgängig* zurücknehmen.

## Zu den Gleismaßen

Längen, Radien und Winkel stammen aus Unterlagen der Hersteller und aus
Händlerangaben. Wo das gerade Stück einer Weiche nicht angegeben ist, ergibt es
sich aus dem Parallelgleisabstand. Steht statt einer Artikelnummer eine
Bezeichnung (z. B. „EW2 re“), ließ sich die Nummer nicht sicher ermitteln.
Kreuzungen sind mit zwei gleich langen Strängen angenommen, außer bei Fleischmann
Profi (200/210 mm) und LGB (300/341 mm). Vor dem Kauf bitte mit dem Katalog
vergleichen.

Nicht enthalten, weil die Maße nicht sicher zu ermitteln waren: Minitrix-Bogenweichen
R1/R2 (14956/14957), Fleischmann-Schnellfahrweiche (6178–6181), Märklin-M-Kreuzung
5215 und die LGB-Dreiwegweiche. Bei der Minitrix-15°-Weiche sind die geraden Stücke vor
und nach dem Bogen aus dem Parallelabstand 33,6 mm berechnet.

## Technik

- `mobahn.goc` Hauptmodul: Objekte, Oberfläche, gemeinsamer Zustand und
  alle `@method`-Wrapper; `gtypes.goh`/`gclasses.goh`/`gstate.goh` nur
  Deklarationen. Implementierung in eigenen Modulen: `gtrack.goc`
  Gleissysteme und Geometrie, `gobj.goc` Zeichenobjekte und Gleisenden,
  `gtool.goc` Mauswerkzeuge, `gcmd.goc` Befehle, `gsym.goc` Gebäude,
  `gliste.goc` Stückliste und Maßstab, `gctrl.goc` Werkzeuggruppen,
  `gdoc.goc` Dokument und Druck, `gmath.goc` Umrechnung; zu jedem Modul
  eine gleichnamige `.goh` nur mit Deklarationen. `gdraw.goh` GeoDraw-Teil
  und `gplan.goh` Menü/Leiste/Dialoge Anlage sind Oberflächen-Ressourcen,
  `gicon.goh`/`glogo.goh` Bilddaten.
- Einstieg in den Quelltext: Der Kopf von `mobahn.goc` erklärt Aufbau und Ablauf
  am Beispiel „Gleis ansetzen“.
- Neues Gleisstück oder System: siehe Kopf von `gtrack.goc`.
- `tools/make_icon.py` erzeugt die Symbole, `tools/pruefe_tasten.py` prüft die
  unterstrichenen Buchstaben der Menüs.
- Kennung MOBA, Dokumente MOBD, Hersteller-ID 16506.
- Grundlage: [GeoGrundriss](https://github.com/JMGeithain/freegeos-geogrundriss) 1.1.

## Bauen

Mit dem FreeGEOS-SDK (bluewaysw/pcgeos, CI-latest) und Open Watcom 2:

```
cp -r Modelleisenbahn $LOCAL_ROOT/Appl/Modelleisenbahn
cd $LOCAL_ROOT/Appl/Modelleisenbahn
mkmf && pmake depend
pmake mobahn.geo mobahnec.geo
```

- **1.1.1** – `.goh`-nach-`.goc`-Umbau auf 1.1 übertragen: Implementierung in
  neun eigenen Modulen, `.goh` nur noch Deklarationen, `@method`-Wrapper im
  Hauptmodul, Verhalten unverändert.
- **1.1** – sechs neue Gleissysteme: Märklin M-Gleis, Fleischmann Profi-Gleis, Roco
  geoLine, Minitrix, LGB und Rokuhan; Auswahllisten und Stückliste nach Spurweite
  sortiert; Kreuzungen und DKW mit verschieden langen Strängen, links und rechts.
- **1.0.1** – sprechende Variablennamen im ganzen Quelltext
  (Planer-Engine-Glossar des Küchenplaners übertragen und
  Modelleisenbahn-eigene Kurzcluster, Glossar in
  `ARCHITEKTUR.md`), Verhalten unverändert; echte Hilfe
  `MOBAHNH.000` im Paket.
- **1.0** – erste Fassung.

---

2026 © Johannes Möller, Syhra · Apache-2.0 · Marken- und Produktnamen gehören
ihren Inhabern.

## Echte GeoWrite-Hilfe (25. Dezember 2026)

Aus `hilfe/modelleisenbahn.txt` wurde die compilierte Hilfedatei `fertig/MOBAHNH.000` („Modelleisenbahn Hilfe“) erzeugt (mit `tools/hilfe.py`; Inhaltsverzeichnis mit blauen Pfeilen). Sie gehört nach `USERDATA\HELP`; F1 bzw. das Fragezeichen öffnet sie. Nur eine Sprachfassung mit demselben Langnamen darf dort liegen. In 1.1.1 unverändert übernommen.
