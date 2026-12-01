"""1280x720 thumbnail."""
import sys
sys.path.insert(0, ".")
from lib.gfx import BLUE, GREEN
from lib.thumb import thumbnail

thumbnail(sys.argv[1] if len(sys.argv) > 1 else "output/v022_abfindung/thumbnail.png",
          "Abfindung:", "Was bleibt?",
          [("Dezember", "13.070 €", BLUE), ("Januar", "14.730 €", GREEN)],
          ("von brutto", "20.000 €", "nachgerechnet", (180, 120, 20)), ("Fünftelregelung", "Steuer 2026"))
