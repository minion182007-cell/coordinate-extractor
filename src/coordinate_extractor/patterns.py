import re



GPS_DECIMAL_PATTERN = re.compile(
    r"""
    (?P<lat>[+-]?(?:90(?:\.0+)?|[0-8]?\d(?:\.\d+)?))
    \s*[,;]\s*
    (?P<lon>[+-]?(?:180(?:\.0+)?|1[0-7]\d(?:\.\d+)?|[0-9]?\d(?:\.\d+)?))
    """,
    re.VERBOSE,
)



GPS_DMS_PATTERN = re.compile(
    r"""
    (?P<lat_deg>\d{1,2})°\s*
    (?P<lat_min>[0-5]?\d)'\s*
    (?P<lat_sec>[0-5]?\d(?:\.\d+)?)"\s*
    (?P<lat_dir>[NS])
    \s*[,;]?\s*
    (?P<lon_deg>\d{1,3})°\s*
    (?P<lon_min>[0-5]?\d)'\s*
    (?P<lon_sec>[0-5]?\d(?:\.\d+)?)"\s*
    (?P<lon_dir>[EW])
    """,
    re.VERBOSE | re.IGNORECASE,
)

SK42_PATTERN = re.compile(
    r"""
    (?<!\w)
    X\s*[:=]\s*(?P<x>[+-]?\d+(?:\.\d+)?)
    \s*[,;]?\s*
    Y\s*[:=]\s*(?P<y>[+-]?\d+(?:\.\d+)?)
    (?!\s*[,;]?\s*Z\s*[:=])
    """,
    re.VERBOSE | re.IGNORECASE,
)


GSK2011_GEOGRAPHIC_PATTERN = re.compile(
    r"""
    (?P<lat_deg>\d{1,2})°
    \s*(?P<lat_min>\d{1,2})'
    \s*(?P<lat_sec>\d{1,2}(?:\.\d+)?)"
    \s*с\.?\s*ш\.?
    \s*
    (?P<lon_deg>\d{1,3})°
    \s*(?P<lon_min>\d{1,2})'
    \s*(?P<lon_sec>\d{1,2}(?:\.\d+)?)"
    \s*в\.?\s*д\.?
    (?:\s*(?P<height>[+-]?\d+(?:\.\d+)?)\s*м)?
    """,
    re.VERBOSE | re.IGNORECASE,
)


GSK2011_RECTANGULAR_PATTERN = re.compile(
    r"""
    (?<!\w)
    X\s*[:=]\s*(?P<x>[+-]?\d+(?:\.\d+)?)
    \s*[,;]?\s*
    Y\s*[:=]\s*(?P<y>[+-]?\d+(?:\.\d+)?)
    \s*[,;]?\s*
    Z\s*[:=]\s*(?P<z>[+-]?\d+(?:\.\d+)?)
    """,
    re.VERBOSE | re.IGNORECASE,
)

MGRS_PATTERN = re.compile(
    r"""
    (?<![A-Z0-9])
    (?P<zone>0?[1-9]|[1-5]\d|60)
    (?P<band>[C-HJ-NP-X])
    \s*
    (?P<square>[A-HJ-NP-Z]{2})
    \s*
        (?P<easting>\d{1,5})
    \s*
    (?P<northing>\d{1,5})
    """,
    re.VERBOSE | re.IGNORECASE,
)