"""1280x720 thumbnail."""
import sys
sys.path.insert(0, ".")
from lib.gfx import BLUE, RED
from lib.thumb import thumbnail

thumbnail(sys.argv[1] if len(sys.argv) > 1 else "output/v021_dienstwagen/thumbnail.png",
          "Dienstwagen", "oder Gehalt?",
          [("+400 € Gehalt", "+203 €", BLUE), ("Verbrenner", "−399 €", RED)],
          ("E-Auto", "−98 €", "netto im Monat", (16, 150, 105)), ("5.000 € brutto", "nachgerechnet"))
