from .patterns import GPS_DECIMAL_PATTERN, GPS_DMS_PATTERN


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