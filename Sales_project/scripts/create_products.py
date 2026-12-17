import sys
from pathlib import Path

# Permet d'importer "utils" quand on lance le script depuis n'importe où
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from utils.helpers import clean_lines, parse_products
from utils.product import Product

with open(BASE_DIR / "data" / "raw" / "data.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

lines = clean_lines(lines)
data = parse_products(lines)
products = [Product(n, p, q) for n, p, q in data]

total_sales = 0
for p in products:
    print(f"{p.name}: {p.total_value()}")
    total_sales += p.total_value()

print(f"📊 Total Sales: {total_sales}")
