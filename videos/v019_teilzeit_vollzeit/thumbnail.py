"""1280x720 thumbnail."""
import sys
sys.path.insert(0, ".")
from lib.gfx import BLUE, GREEN
from lib.thumb import thumbnail

thumbnail(sys.argv[1] if len(sys.argv) > 1 else "output/v019_teilzeit_vollzeit/thumbnail.png",
          "Teilzeit oder", "Vollzeit?",
          [("40 Stunden", "2.333 €", BLUE), ("30 Stunden", "1.841 €", GREEN)],
          ("10 Jahre Teilzeit", "−86 €", "Rente pro Monat", (180, 60, 60)), ("netto", "nachgerechnet"))
