import datetime as dt

from src.parser import build_filters, normalize_award


def test_build_filters():
    f = build_filters(
        award_category="contracts",
        keywords=["cybersecurity"],
        naics_codes=["541511"],
        recipient_name="Palantir",
        agency="Department of Defense",
        min_award_amount_usd=1000000,
        days_back=90,
        today=dt.date(2026, 12, 13),
    )
    assert f["award_type_codes"] == ["A", "B", "C", "D"]
    assert f["naics_codes"] == ["541511"]
    assert f["keywords"] == ["cybersecurity"]
    assert f["recipient_search_text"] == ["Palantir"]
    assert f["agencies"][0]["name"] == "Department of Defense"
    assert f["award_amounts"] == [{"lower_bound": 1000000.0}]


def test_normalize_award():
    row = normalize_award({
        "generated_internal_id": "CONT_AWD_36C10B24F0365_3600",
        "Award ID": "36C10B24F0365",
        "Recipient Name": "SPREZZATURA MANAGEMENT CONSULTING, LLC",
        "Award Amount": 401479579.64,
        "Awarding Agency": "Department of Veterans Affairs",
        "Contract Award Type": "DELIVERY ORDER",
        "Start Date": "2024-09-27",
        "End Date": "2027-10-29",
        "Place of Performance State Code": "VA",
        "Description": "OMEGA Engineering Services",
    }, "contracts")
    assert row["awardId"] == "36C10B24F0365"
    assert row["awardAmountUsd"] == 401479579.64
    assert row["endDate"] == "2027-10-29"
    assert row["awardUrl"] == "https://www.usaspending.gov/award/CONT_AWD_36C10B24F0365_3600"
