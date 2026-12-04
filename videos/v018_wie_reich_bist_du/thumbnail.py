"""1280x720 thumbnail."""
import sys
sys.path.insert(0, ".")
from lib.gfx import AMBER, BLUE
from lib.thumb import thumbnail

thumbnail(sys.argv[1] if len(sys.argv) > 1 else "output/v018_wie_reich_bist_du/thumbnail.png",
          "Wie reich", "bist du?",
          [("Mitte", "131.000 €", BLUE), ("Top 10 %", "1 Mio. €", AMBER)],
          ("Eigentümer", "7,8×", "so viel wie Mieter", (16, 150, 105)), ("Deutschland", "EZB-Daten 2026"))
