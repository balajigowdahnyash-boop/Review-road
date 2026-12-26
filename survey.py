import csv
import io
import math

COLUMNS = ("Road", "Road Health", "Potholes", "Waterlogging", "Priority")
PRIORITIES = {"Low", "Medium", "High", "Critical"}

def parse_survey(text):
    """Validate a road survey CSV and return normalized rows."""
    reader = csv.DictReader(io.StringIO(text))
    if reader.fieldnames is None or set(reader.fieldnames) != set(COLUMNS) or len(reader.fieldnames) != len(COLUMNS):
        raise ValueError("CSV must contain exactly: " + ", ".join(COLUMNS))
    rows = []
    for line, row in enumerate(reader, 2):
        try:
            if None in row or any(row[key] is None for key in COLUMNS):
                raise ValueError()
            road = row["Road"].strip()
            health = float(row["Road Health"])
            potholes = int(row["Potholes"])
            water = row["Waterlogging"].strip().title()
            priority = row["Priority"].strip().title()
            if not road or not math.isfinite(health) or not 0 <= health <= 100 or potholes < 0:
                raise ValueError()
            if water not in {"Yes", "No"} or priority not in PRIORITIES:
                raise ValueError()
            rows.append(dict(zip(COLUMNS, (road, health, potholes, water, priority))))
        except (ValueError, TypeError):
            raise ValueError(f"Invalid data on CSV line {line}. Check the road name, score (0–100), nonnegative integer potholes, Yes/No waterlogging and priority.") from None
    if not rows:
        raise ValueError("CSV contains no road records.")
    return rows
