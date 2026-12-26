import csv
import io
import math


def estimate_repair(area, depth, rate, count, labour):
    """Return an illustrative quantity and cost estimate, not a quotation."""
    values = (area, depth, rate, count, labour)
    if any(not math.isfinite(v) or v < 0 for v in values):
        raise ValueError('Inputs must be finite and nonnegative.')
    if depth == 0 or int(count) != count:
        raise ValueError('Depth must be positive and count must be an integer.')
    volume = area * depth
    material = volume * rate
    labour_cost = count * labour
    total = material + labour_cost
    if not all(math.isfinite(v) for v in (volume, material, labour_cost, total)):
        raise ValueError('Estimate exceeds supported range.')
    return {'volume': volume, 'material': material, 'labour': labour_cost, 'total': total}


def safe_csv(rows, columns):
    """Export rows with spreadsheet formula injection protection."""
    out = io.StringIO(newline='')
    writer = csv.DictWriter(out, fieldnames=columns)
    writer.writeheader()
    for row in rows:
        clean = {}
        for key in columns:
            value = row.get(key, '')
            if isinstance(value, str) and value.lstrip().startswith(('=', '+', '-', '@', '\t', '\r', '\n')):
                value = "'" + value
            clean[key] = value
        writer.writerow(clean)
    return out.getvalue()
