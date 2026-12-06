from .patterns import GPS_DECIMAL_PATTERN, GPS_DMS_PATTERN
from .patterns import (
    GPS_DECIMAL_PATTERN,
    GPS_DMS_PATTERN,
    SK42_PATTERN,
    GSK2011_GEOGRAPHIC_PATTERN,
    GSK2011_RECTANGULAR_PATTERN,
)
from .patterns import MGRS_PATTERN

def extract_gps_decimal(text: str) -> list[tuple[float, float]]:
    result = []

    for match in GPS_DECIMAL_PATTERN.finditer(text):
        latitude = float(match.group("lat"))
        longitude = float(match.group("lon"))
        result.append((latitude, longitude))

    return result


def extract_gps_dms(text: str) -> list[tuple[float, float]]:
    result = []

    for match in GPS_DMS_PATTERN.finditer(text):
        lat_deg = float(match.group("lat_deg"))
        lat_min = float(match.group("lat_min"))
        lat_sec = float(match.group("lat_sec"))

        lon_deg = float(match.group("lon_deg"))
        lon_min = float(match.group("lon_min"))
        lon_sec = float(match.group("lon_sec"))

        latitude = lat_deg + lat_min / 60 + lat_sec / 3600
        longitude = lon_deg + lon_min / 60 + lon_sec / 3600

        if match.group("lat_dir").upper() == "S":
            latitude = -latitude

        if match.group("lon_dir").upper() == "W":
            longitude = -longitude

        result.append((latitude, longitude))

    return result


def extract_gps(text: str) -> dict[str, list[tuple[float, float]]]:
    return {
        "decimal": extract_gps_decimal(text),
        "dms": extract_gps_dms(text),
    }
def extract_sk42(text: str) -> list[tuple[float, float]]:
    result = []

    for match in SK42_PATTERN.finditer(text):
        x = float(match.group("x"))
        y = float(match.group("y"))

        result.append((x, y))

    return result


def _dms_to_decimal(degrees: float, minutes: float, seconds: float) -> float:
    return degrees + minutes / 60 + seconds / 3600


def extract_gsk2011_geographic(
    text: str,
) -> list[tuple[float, float, float | None]]:
    result = []

    for match in GSK2011_GEOGRAPHIC_PATTERN.finditer(text):
        lat_deg = float(match.group("lat_deg"))
        lat_min = float(match.group("lat_min"))
        lat_sec = float(match.group("lat_sec"))

        lon_deg = float(match.group("lon_deg"))
        lon_min = float(match.group("lon_min"))
        lon_sec = float(match.group("lon_sec"))

        # Проверяем допустимые диапазоны
        if lat_deg > 90 or lon_deg > 180:
            continue

        if lat_min >= 60 or lon_min >= 60:
            continue

        if lat_sec >= 60 or lon_sec >= 60:
            continue

        if lat_deg == 90 and (lat_min != 0 or lat_sec != 0):
            continue

        if lon_deg == 180 and (lon_min != 0 or lon_sec != 0):
            continue

        latitude = _dms_to_decimal(lat_deg, lat_min, lat_sec)
        longitude = _dms_to_decimal(lon_deg, lon_min, lon_sec)

        height_value = match.group("height")
        height = float(height_value) if height_value else None

        result.append((latitude, longitude, height))

    return result


def extract_gsk2011_rectangular(
    text: str,
) -> list[tuple[float, float, float]]:
    result = []

    for match in GSK2011_RECTANGULAR_PATTERN.finditer(text):
        x = float(match.group("x"))
        y = float(match.group("y"))
        z = float(match.group("z"))

        result.append((x, y, z))

    return result


def extract_gsk2011(text: str) -> dict:
    return {
        "geographic": extract_gsk2011_geographic(text),
        "rectangular": extract_gsk2011_rectangular(text),
    }
def extract_mgrs(text: str) -> list[dict[str, str]]:
    result = []

    for match in MGRS_PATTERN.finditer(text):
        result.append({
            "zone": match.group("zone"),
            "band": match.group("band").upper(),
            "square": match.group("square").upper(),
            "easting": match.group("easting"),
            "northing": match.group("northing"),
        })

    return result