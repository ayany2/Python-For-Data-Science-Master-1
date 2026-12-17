def clean_lines(lines):
    """Version 1: sans list comprehension."""
    cleaned = []
    for line in lines:
        line = line.strip()          # enlève espaces et \n
        if line != "":               # ignore les lignes vides
            cleaned.append(line)
    return cleaned


def clean_lines_comp(lines):
    """Version 2: avec list comprehension."""
    return [line.strip() for line in lines if line.strip()]


def parse_products(lines):
    """Convertit chaque ligne 'nom,prix,quantité' en tuple (str, float, int).
    Les lignes mal formées sont ignorées."""
    products = []
    for line in lines:
        parts = line.split(",")
        if len(parts) != 3:
            continue
        name, price, quantity = (p.strip() for p in parts)
        if not name:
            continue
        try:
            products.append((name, float(price), int(quantity)))
        except ValueError:
            continue
    return products
