"""1280x720 thumbnail."""
import sys
sys.path.insert(0, ".")
from lib.gfx import BLUE, GREEN
from lib.thumb import thumbnail

thumbnail(sys.argv[1] if len(sys.argv) > 1 else "output/v017_gehalt_oder_extras/thumbnail.png",
          "Mehr Gehalt", "oder Gutschein?",
          [("+50 € brutto", "+27,55 €", BLUE), ("Gutschein", "= +91 €", GREEN)],
          ("Jobticket", "+122 €", "so viel wie brutto", (16, 150, 105)), ("3.500 € brutto", "nachgerechnet"))
