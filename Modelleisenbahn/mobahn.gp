##############################################################################
#
#  PROJEKT:   Modelleisenbahn 1.1.2 fuer FreeGEOS
#  DATEI:     mobahn.gp  -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     mobahn.app
longname "Modelleisenbahn"

# Kennung MOBA mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "MOBA"
tokenid    16506

type   appl, process, single
class  GProcessClass
appobj GApp

heapspace 8000
stack     8000

# Neue Bibliotheken nur unten anhaengen: In gespeicherten Gleisplaenen
# stehen Verweise auf Klassen ueber die Nummer der Bibliothek.
library geos
library ui
library ansic
library grobj
library spool
library ruler
library bitmap
library spline
library text
library spell
library color
library impex

resource AppResource    ui-object
resource Interface      ui-object
resource FileMenuUI     ui-object
resource EditMenuUI     ui-object
resource OptionsMenuUI  ui-object
resource GeometryMenuUI ui-object
resource AttributeMenuUI ui-object
resource TextMenuUI     ui-object
resource ToolBarsUI     ui-object
resource PlanUI         ui-object
resource TrackToolUI    ui-object read-only shared
resource FlexToolUI     ui-object read-only shared
resource BoardToolUI    ui-object read-only shared
resource SymbolToolUI   ui-object read-only shared
resource DimToolUI      ui-object read-only shared
resource ListToolUI     ui-object read-only shared
resource PlanDlgUI      ui-object
resource PrevUI         ui-object
resource ICONRESOURCE   lmem read-only shared
resource StringsUI      lmem read-only shared
resource DocGroupUI     object
resource DocTempUI      object read-only shared
resource DispTempUI     ui-object read-only shared
resource BodyTempUI     object read-only shared

resource DocCode        code read-only shared
resource MathCode       code read-only shared
resource ObjCode        code read-only shared
resource SymCode        code read-only shared
resource TrackCode      code read-only shared
resource DrawCode       code read-only shared
resource ListCode       code read-only shared
resource ToolCode       code read-only shared
resource BuildCode      code read-only shared
resource CmdCode        code read-only shared
resource CtrlCode       code read-only shared

# Klassen, die in der Dokumentdatei stehen (Reihenfolge nicht aendern)
export GBodyClass

# uebrige Klassen
export GDocumentClass
export GDisplayClass
export GHeadClass
export GPrevClass
export GPlanControlClass
