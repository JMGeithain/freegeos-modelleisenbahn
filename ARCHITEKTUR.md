# Architektur – Modelleisenbahn für FreeGEOS

Umbau 1.0.2 (27. Dezember 2026, Muster Notensatz 2.0.1), in 1.1.1 auf den
Stand 1.1 (sechs neue Gleissysteme, 19 Systeme) übertragen: Die
Implementierung steht in neun eigenen `.goc`-Modulen, die
gleichnamigen `.goh`-Dateien enthalten nur Deklarationen
(Typen, Tabellen als `extern`, Prototypen). Alle 55
`@method`-Wrapper stehen im Hauptmodul `mobahn.goc`, weil
`@method` derselben Klasse über mehrere `.goc` verteilt je
eine Klassenkopie erzeugte, von denen nur eine bindet; die
Methoden-Körper stehen als gewöhnliche Funktionen in den
Modulen (`CmdSetTool`, `DocVisDraw`, … mit
`pself`/`oself`/`message`), `@callsuper()` bleibt im Wrapper
in derselben Reihenfolge wie vorher. Wo `@callsuper()` in der
Mitte stand, ist der Körper in `…Before`/`…After` geteilt;
wo es bedingt war, meldet der Körper per Rückgabewert, ob der
Wrapper es rufen muss.

- `mobahn.goc` – Hauptmodul: Objekte, Oberfläche, Definition
  des gemeinsamen Zustands, `@classdecl`, Methoden-Wrapper,
  Texte der Ressource `StringsUI`.
- `gtypes.goh` – Konstanten und gemeinsame Typen.
- `gclasses.goh` – Klassen-Deklarationen.
- `gstate.goh` – gemeinsamer Zustand als `extern` (eine Kopie,
  definiert im Hauptmodul; Farbtabelle in `gobj.goc`).
- `gdoc.goc` Dokument/Lineale/Drucken, `gmath.goc` Umrechnung
  und Zahlen als Text, `gtrack.goc` Gleissysteme/Geometrie
  (Tabellen `gaugeDefinitions`/`trackSystems`), `gobj.goc`
  Zeichenobjekte/Gleisenden, `gsym.goc` Gebäude-Katalog
  (`catalogPieces`) und Vorschau, `gliste.goc` Stückliste,
  `gtool.goc` Mauswerkzeuge (Werkzeug-Zustand dort definiert,
  von `gcmd.goc` per `extern` benutzt), `gcmd.goc` Befehle,
  `gctrl.goc` Werkzeuggruppen.
- In `.goh` bleibt nur Daten/Oberfläche: `gdraw.goh` und
  `gplan.goh` (Menüs, Leisten, Dialoge, Texte als Ressourcen),
  `gicon.goh`/`glogo.goh` (Bilddaten).

Das Zeichenblatt ist ein GrObjBody der GrObj-Bibliothek; ein
Gleis ist eine Gruppe aus dem Bild (Bettung und Schienen als
Grafikfolge) und je Gleisende einer kurzen unsichtbaren Linie.
Eine Marke im Linienattribut (`MARK_…`, Gehrungsgrenze) sagt,
was ein Objekt ist; `CollectOpenEnds()` sammelt daraus offene
Gleisenden und Zähler für Stückliste und Prüfung. Gerechnet
wird am Modell in U = 1/100 Millimeter, auf dem Blatt in
Punkten mit 16 Bit Nachkomma. Der Kopf von `mobahn.goc`
erklärt den Ablauf am Beispiel „Gleis ansetzen“.

Beweis 1.0.2: NC/EC 0 Compiler-Warnungen, Menübuchstaben-Test
grün, String-Literale bytegleich bis auf „Version 1.0.2“,
Basebox Alt-Dokument/Kernfunktionen/Info/ESC/F1, Johannes-
Retest vor Upload. Token MOBA/MOBD, Hersteller-ID 16506 und
Ressourcen unverändert.

## Glossar sprechende Namen 1.0.1

Regel wie beim Küchenplaner-Muster 1.0.1 (Johannes,
27.12.2026: kryptische Namen umbenennen, Verhalten
unverändert). Das Planer-Engine-Glossar des Küchenplaners ist
hier übertragen, dazu die Modelleisenbahn-eigenen Kurzcluster:

1. **Typen sagen, was sie sind, Felder sagen, was sie
   enthalten** (`TrackPiece{origin, gauge, kind, pathCount,
   endCount, markKind, pieceId, radiusMm, paths, ends}`).
2. **Lokale Namen sagen ihre Rolle in dieser Funktion**
   (`track`, `object`, `mousePoint`, `textEnd`, `memoryHandle`).
   Kurzes `i`/`j`/`x`/`y` in engen Schleifen und Koordinaten
   (`FixedPoint.x/y`, `PlanElement.x1…y2`) darf bleiben.
3. **Nicht anfassen:** Ressourcen-/Token-Namen (`MOBA`, `MOBD`,
   Hersteller-ID 16506), UI-Objektnamen, Nachrichtennamen
   (`MSG_GP_…`), Instanzvariablen (`GBI_…`, `GVI_…`, `GPCI_…`),
   sichtbare Texte außer der Versionsnummer, gespeicherte
   Dokumentdaten (Markenwerte, System-/Stücknummern).
   String-Literale bleiben bytegleich (geprüft, einzige
   Änderung „Version 1.0.1“).
4. **Kommentare mit umbenennen**, wo sie alte Namen nennen.
5. **Beweis:** Menübuchstaben-Test grün, NC/EC 0
   Compiler-Warnungen, Basebox Alt-Dokument/Kernfunktionen/
   Info/ESC/F1, Johannes-Retest vor Upload.

### Planer-Engine (aus dem Küchenplaner-Glossar)

| Bereich | alt → neu |
|---|---|
| Typen | `FPt` → `FixedPoint`, `Xform{c,ex,ey}` → `PlanTransform{center,xAxis,yAxis}`, `GhostLine` bleibt |
| Zustand | `gBody/gScale` → `activeBody/activeScale`, `curTool/toolBusy` → `currentTool/toolSwitching`, `opts` → `planOptions`, `undoLast` → `undoLastObject`, `snapMm/gridMm` → `snapGridMm/visibleGridMm`, `haveLast` → `haveLastEnd` |
| Zug/Vorschau | `p0/p1` → `dragStart/dragEnd`, `dragging` → `mouseDragging`, `ghost/nGhost/ghostOn` → `ghostLines/ghostLineCount/ghostVisible`, `symPos` → `symbolPosition` |
| Konstanten | `T_…` → `TOOL_…` (`T_DIM` → `TOOL_DIMENSION`), `OP_…` → `OPTION_…`, `C_…` → `COLOR_…` (`C_WHT/C_BLK` → `COLOR_WHITE/COLOR_BLACK_PLAN`), `PF_…` → `PART_…`, `DEF_…` → `DEFAULT_…`, `MAXPIECE/MAXGHOST` → `PIECE_MAX/GHOST_LINE_MAX` |
| Rechnen/Text | `AbsW` → `AbsoluteFixed`, `Hypot` → `VectorLength`, `Dot` → `DotProduct`, `Along` → `PointAlong`, `Rot/Renorm` → `RotateVector/RenormalizeDirection`, `PutS/PutN/PutM/PutCm/PutField` → `AppendText/AppendNumber/AppendMeters/AppendCentimeters/AppendListField`, `WW(…)` → `FixedAsDWord(…)`, `RND` → `RoundToPoint` |
| Objekte/Dokument | `GetXform/ApplyVec` → `ReadTransform/ApplyVector`, `rgb` → `colorRgbTable`, `GetMap/SetMap` → `ReadMapBlock/WriteMapBlock`, `DocObj` → `DocumentObject`, `SetBounds` → `ApplySheetBounds`, `FillPart` → `FillControlPart` |
| Werkzeuge/Befehle | `Status/StatusHint/Tell` → `SetStatusText/ShowToolHint/ShowMessage`, `Direction` → `DirectionAndLength`, `ShowMove` → `ShowDragPreview`, `Finish` → `FinishDrag`, `BuildList` → `BuildPartsList`, `CatStart` → `CategoryStart` |
| Lokale Rollen | `o/obj` → `object`, `p` → `point`/`textEnd`, `c` → `center`, `u/v` → `direction`/`vector`, `mh/bi/psr/la/aa/au/gi/bh/gs` → `…Handle/bodyInstance/pageSizeReport/lineAttr/areaAttr/undoAction/initData/bodyHandle/graphicsState`, `buf` → `textBuffer`, `ans/old/dir/ang/len` → `answer/oldScale/existingDirection/angle/length` |

### Modelleisenbahn-eigene Teile

| Bereich | alt → neu |
|---|---|
| Gleisdaten | `GaugeDef{width,scale10,minR,color}` → `GaugeDefinition{railSpacingU,scaleTimes10,minimumRadiusMm,beddingColor}`, `PieceDef{kind,l,r,a,o,t}` → `TrackPieceDefinition{kind,straightLengthU,radiusU,angleHundredths,leadInU,leadOutU}`, `SystemDef{gauge,count,def,art}` → `TrackSystemDefinition{gauge,pieceCount,pieces,articleNumbers}` |
| Stränge/Enden | `Path{s,d,l,c,h,e,t}` → `TrackPath{start,startDirection,leadInU,chord,chordLengthU,endDirection,leadOutU}`, `PEnd{p,d}` → `TrackEnd{positionU,direction}`, `OpenEnd{p,d,gauge}` → `OpenTrackEnd{position,direction,gauge}`, `Track{o,np,ne,mark,id,radius,path,end}` → `TrackPiece{origin,pathCount,endCount,markKind,pieceId,radiusMm,paths,ends}` |
| Konstanten | `G_…` → `GAUGE_…`, `K_…` → `KIND_…` (`K_STR/K_WL/K_DKW/K_BUF` → `KIND_STRAIGHT/KIND_TURNOUT_LEFT/KIND_DOUBLE_SLIP/KIND_BUFFER_STOP`), `MAXEND/MAXSYS/MAXSYM/MAXPT` → `OPEN_END_MAX/SYSTEM_MAX/SYMBOL_MAX/PATH_POINT_MAX`, `E_…` → `ELEMENT_…`, `CAT_REAL/NSYM` → `CATEGORY_REAL_SIZE/CATALOG_COUNT`, `STUB/JOIN_MM/CATCH_PT/SNAP_PT/PREV_W/PREV_H` → `END_STUB_POINTS/JOIN_TOLERANCE_MM/CATCH_POINTS/SNAP_POINTS/PREVIEW_WIDTH/PREVIEW_HEIGHT` |
| Tabellen | `STR/CUR/WLR/BLR/W3/WY/KX/DKW/BUF` → `STRAIGHT/CURVE/TURNOUT_PAIR/CURVED_TURNOUT_PAIR/THREE_WAY_TURNOUT/Y_TURNOUT/CROSSING_PIECE/DOUBLE_SLIP_PIECE/BUFFER_PIECE`, `SYS/NSYSTEM` → `SYSTEM_ENTRY/SYSTEM_COUNT`, `R/O/E/L/S/END` → `SHAPE_RECT/SHAPE_ROUND/SHAPE_ELLIPSE/SHAPE_LINE/SHAPE_ACROSS/ELEMENTS_END`, `gauges/systems/pZ…pG` → `gaugeDefinitions/trackSystems/piecesZ…piecesG`, `syms/SymDef/SymEl/e00…e62` → `catalogPieces/CatalogPiece/PlanElement/elements00…elements62`, Felder `cat/w/h/el` → `category/lengthDm/widthDm/elements`, `t/f` → `kind/fill` |
| Zustand | `curSys/curPiece/attEnd/curveEnd/minR` → `currentSystem/currentPiece/chosenAttachEnd/curveAttachEnd/minimumRadiusMm`, `symCat/symId/symW/symH/symRot` → `chosenCategory/chosenSymbolId/chosenSymbolWidthMm/chosenSymbolDepthMm/chosenSymbolRotation`, `ends/nEnds/nJoints` → `openEnds/openEndCount/jointCount`, `pieceCount/flexCount/flexLen/flexMinR/trackLen/symCount` → `pieceCounts/flexCounts/flexLengthsMm/flexMinimumRadiusMm/trackLengthMm/symbolCounts`, `lastEnd/lastDir/freeDir` → `lastEndPosition/lastEndDirection/freeTrackDirection`, `hookP/hookD/hookEnd/tr1/tr2/nTrack/useEnd` → `hookPoint/hookDirection/hookEndIndex/firstDragTrack/secondDragTrack/dragTrackCount/usedEndIndex`, `newL/newT/newR/newB` → `newLeft/newTop/newRight/newBottom` |
| Funktionen | `MakePiece/Attach/EndOnSheet/MakeFlex/MakeJoin/FindEnds/SetPath/PathEnd/PathPoints/ToPoints/DrawBar/DrawTrack/PutPiece/PieceLen` → `MakeTrackPiece/AttachTrackPiece/EndPositionOnSheet/MakeFlexTrack/MakeJoinTracks/FindTrackEnds/SetTrackPath/TrackPathEnd/TrackPathPoints/FixedPointsToPoints/DrawTrackBar/DrawTrackPiece/AppendPieceDescription/TrackPieceLength`, `CollectEnds/FindEnd/Meets/NoteEnd/NoteTrack/Walk/Refresh/BodyFile/AddTrack/AddGString` → `CollectOpenEnds/FindOpenEnd/EndsMeet/NoteOpenEnd/NoteTrackPiece/WalkObjects/RefreshSheet/BodyFileHandle/AddTrackPiece/AddGraphicsString`, `HookPiece/ChooseEnd/FlexTo/PlaceTracks/PlaceUndoable/AddBoard/SnapDir` → `HookTrackPiece/ChooseAttachEnd/FlexTrackTo/PlaceDragTracks/PlaceDragTracksUndoable/AddBoardObject/SnapDirection`, `VisibleCenter/CounterCurve/Fill/FirstKind/NextHook/AddCustom/SelectPiece/ShowPiece/ShowSymbol/ShowList/Step/ReadScale/StoreScale/UseSystem` → `VisibleSheetCenter/AddCounterCurve/FillWithStraights/FirstPieceOfKind/NextHookEnd/AddCustomPiece/SelectTrackPiece/ShowTrackPiece/ShowSymbolPreview/ShowPartsList/PlaceOvalStep/ReadBodyScale/StoreBodyScale/UseTrackSystem`, `SymSize/DrawSymbol/DrawPreview` → `SymbolSizeMm/DrawSymbolShape/DrawTrackPreview`, `PutU/PutCount/PutPercent` → `AppendMillimetersFromU/AppendCount/AppendPercent`, `DU/DWFtoW/ROOM` → `UToDeciUnit/DWordFixedToDWord/HAS_ROOM_FOR` |

Umfang 1.0.1: rund 6.700 umbenannte Stellen (Engine- und
Modelleisenbahn-Globale, Konstanten, Typ-/Feldnamen sowie
602 lokale Namen in etwa 110 Funktionen/Methoden), keine
Verhaltensänderung. Hilfe `MOBAHNH.000` und F1-Stand
unverändert übernommen.
