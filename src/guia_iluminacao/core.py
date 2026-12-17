"""Public lighting guide core: recommendation by road type.

Transparent rule table (illustrative, not a substitute for official
standards): each road type has a target illuminance band, a typical LED
wattage, pole height and spacing. Estimates scale with street length.
"""

ROAD_TYPES = {
    "arterial":   {"lux": 30, "watts": 150, "height_m": 12, "spacing_m": 38},
    "collector":  {"lux": 20, "watts": 100, "height_m": 10, "spacing_m": 32},
    "local":      {"lux": 12, "watts": 60,  "height_m": 8,  "spacing_m": 26},
    "pedestrian": {"lux": 8,  "watts": 35,  "height_m": 5,  "spacing_m": 18},
}
HOURS_PER_NIGHT = 11.5
TARIFF_PER_KWH = 0.85  # illustrative currency units
POLE_COST = 4200.0     # illustrative installed cost per pole + LED


def guide(road_type, length_m, sides=1):
    """Recommend LED wattage, spacing and estimates for one street."""
    if road_type not in ROAD_TYPES:
        raise ValueError(f"unknown road_type {road_type!r}; use {sorted(ROAD_TYPES)}")
    if length_m <= 0:
        raise ValueError("length_m must be positive")
    if sides not in (1, 2):
        raise ValueError("sides must be 1 or 2")
    spec = ROAD_TYPES[road_type]
    poles = max(1, round(length_m / spec["spacing_m"])) * sides
    kwh_night = poles * spec["watts"] * HOURS_PER_NIGHT / 1000
    return {
        "road_type": road_type,
        "length_m": length_m,
        "sides": sides,
        "target_lux": spec["lux"],
        "led_watts": spec["watts"],
        "pole_height_m": spec["height_m"],
        "spacing_m": spec["spacing_m"],
        "poles": poles,
        "kwh_night": round(kwh_night, 2),
        "kwh_year": round(kwh_night * 365, 1),
        "energy_cost_year": round(kwh_night * 365 * TARIFF_PER_KWH, 2),
        "install_cost": round(poles * POLE_COST, 2),
        "co2_kg_year": round(kwh_night * 365 * 0.09, 1),
    }


def compare(length_m=1000):
    """Recommendation for every road type at the same length (demo/chart)."""
    return [guide(t, length_m, sides=2 if t == "arterial" else 1) for t in ROAD_TYPES]


def demo():
    streets = [
        ("arterial", 2400, 2),
        ("collector", 1200, 1),
        ("local", 800, 1),
        ("pedestrian", 450, 1),
    ]
    return [guide(t, length, sides) for t, length, sides in streets]
