import pytest

from src.coordinate_extractor.extractor import (
    extract_gps_decimal,
    extract_gps_dms,
    extract_sk42,
    extract_gsk2011,
    extract_mgrs,
)


def test_gps_decimal():
    text = "Москва: 55.7558, 37.6173"

    result = extract_gps_decimal(text)

    assert len(result) == 1
    assert result[0] == pytest.approx((55.7558, 37.6173))


def test_gps_decimal_negative():
    text = "Сидней: -33.8688, 151.2093"

    result = extract_gps_decimal(text)

    assert result[0] == pytest.approx((-33.8688, 151.2093))


def test_gps_dms():
    text = """55°45'20.88"N 37°37'02.28"E"""

    result = extract_gps_dms(text)

    assert len(result) == 1
    assert result[0] == pytest.approx((55.7558, 37.6173))


def test_sk42():
    text = "СК-42: X: 6182129.2 Y: 7413520.8"

    result = extract_sk42(text)

    assert result == [(6182129.2, 7413520.8)]


def test_gsk2011_geographic():
    text = """55°45'14.5" с.ш. 37°37'21.0" в.д. 25.7 м"""

    result = extract_gsk2011(text)

    assert len(result["geographic"]) == 1
    assert result["geographic"][0][2] == 25.7


def test_gsk2011_rectangular():
    text = "X: 6182129.2 Y: 7413520.8 Z: 25.7"

    result = extract_gsk2011(text)

    assert result["rectangular"] == [(6182129.2, 7413520.8, 25.7)]


def test_mgrs():
    text = "Координаты объекта: 37U CQ 12345 67890"

    result = extract_mgrs(text)

    assert result == [
        {
            "zone": "37",
            "band": "U",
            "square": "CQ",
            "easting": "12345",
            "northing": "67890",
        }
    ]


def test_empty_text():
    assert extract_gps_decimal("") == []
    assert extract_gps_dms("") == []
    assert extract_sk42("") == []
    assert extract_mgrs("") == []