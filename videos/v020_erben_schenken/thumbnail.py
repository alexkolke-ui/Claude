"""1280x720 thumbnail."""
import sys
sys.path.insert(0, ".")
from lib.gfx import GREEN, RED
from lib.thumb import thumbnail

thumbnail(sys.argv[1] if len(sys.argv) > 1 else "output/v020_erben_schenken/thumbnail.png",
          "Erben: Was", "ist steuerfrei?",
          [("Ehe", "0 €", GREEN), ("Partner", "84.000 €", RED)],
          ("Freibetrag Kinder", "400.000 €", "seit 2009 gleich", (180, 120, 20)), ("300.000 € Erbe", "nachgerechnet"),
          title_size=92)
