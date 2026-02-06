# very simple utility functions
import math, re, csv, logging
from typing import List, Tuple
from .jawdat_errors import jawdat_InputValidationError

EARTH_RADIUS_KM = 6371.0

# regex patterns
PRIORITY_RE = re.compile(r"^(High|Medium|Low)$")
NAME_RE = re.compile(r"^[\x20-\x7E]+$")  # printable ascii

def jawdat_haversine(lat1, lon1, lat2, lon2):
    # simple haversine
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return EARTH_RADIUS_KM * c

def jawdat_validate_row(row: dict) -> Tuple[bool, str]:
    # validate a csv row
    try:
        customer = row.get("customer","").strip()
        if not customer or not NAME_RE.match(customer):
            return False, "bad_customer"
        try:
            lat = float(row.get("latitude",""))
            lon = float(row.get("longitude",""))
        except Exception:
            return False, "bad_coordinates"
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            return False, "out_of_range_coordinates"
        priority = row.get("priority","").strip()
        if PRIORITY_RE.match(priority) is None:
            return False, "bad_priority"
        try:
            weight = float(row.get("weight_kg",""))
        except Exception:
            return False, "bad_weight"
        if weight < 0:
            return False, "negative_weight"
        return True, ""
    except Exception as e:
        return False, f"exception:{e}"

def jawdat_load_deliveries(csv_path: str, rejected_path: str):
    # load deliveries with validation and rejected output
    from .jawdat_models import jawdat_Delivery
    logger = logging.getLogger("jawdat_logger")
    deliveries = []
    rejected = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            ok, reason = jawdat_validate_row(row)
            if ok:
                deliveries.append(jawdat_Delivery(
                    customer=row["customer"].strip(),
                    latitude=float(row["latitude"]),
                    longitude=float(row["longitude"]),
                    priority=row["priority"].strip(),
                    weight_kg=float(row["weight_kg"]),
                ))
            else:
                rejected.append({**row, "reject_reason": reason})
                logger.warning({"event":"rejected_row","reason":reason,"row":row})
    if rejected:
        with open(rejected_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rejected[0].keys()))
            writer.writeheader()
            writer.writerows(rejected)
    return deliveries
