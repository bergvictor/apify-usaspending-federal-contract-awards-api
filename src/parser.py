"""Pure USASpending.gov API v2 filter builder and award normalization helpers."""
from __future__ import annotations

import datetime as dt
import re
from typing import Any

_WS_RE = re.compile(r"\s+")

AWARD_TYPE_GROUPS = {
    "contracts": ["A", "B", "C", "D"],
    "grants": ["02", "03", "04", "05"],
    "idvs": ["IDV_A", "IDV_B", "IDV_B_A", "IDV_B_B", "IDV_B_C", "IDV_C", "IDV_D", "IDV_E"],
}

FIELDS = [
    "Award ID",
    "Recipient Name",
    "Start Date",
    "End Date",
    "Award Amount",
    "Awarding Agency",
    "Awarding Sub Agency",
    "Contract Award Type",
    "Description",
    "Place of Performance State Code",
    "generated_internal_id",
]


def _clean(val: Any, max_len: int | None = None) -> str | None:
    if val is None:
        return None
    s = _WS_RE.sub(" ", str(val)).strip()
    if not s:
        return None
    return s[:max_len] if max_len else s


def build_filters(
    *,
    award_category: str = "contracts",
    keywords: list[str] | None = None,
    naics_codes: list[str] | None = None,
    recipient_name: str = "",
    agency: str = "",
    min_award_amount_usd: float = 0.0,
    days_back: int = 90,
    today: dt.date | None = None,
) -> dict[str, Any]:
    ref = today or dt.date.today()
    start = (ref - dt.timedelta(days=max(7, days_back))).isoformat()
    codes = AWARD_TYPE_GROUPS.get((award_category or "contracts").lower(), AWARD_TYPE_GROUPS["contracts"])
    filters: dict[str, Any] = {
        "award_type_codes": codes,
        "time_period": [{"start_date": start, "end_date": ref.isoformat()}],
    }

    clean_kw = [str(k).strip() for k in (keywords or []) if str(k).strip()]
    if clean_kw:
        filters["keywords"] = clean_kw

    clean_naics = [str(n).strip() for n in (naics_codes or []) if str(n).strip()]
    if clean_naics:
        filters["naics_codes"] = clean_naics

    rec = _clean(recipient_name)
    if rec:
        filters["recipient_search_text"] = [rec]

    ag = _clean(agency)
    if ag:
        filters["agencies"] = [{"type": "awarding", "tier": "toptier", "name": ag}]

    if min_award_amount_usd and min_award_amount_usd > 0:
        filters["award_amounts"] = [{"lower_bound": float(min_award_amount_usd)}]

    return filters


def normalize_award(raw: dict[str, Any], award_category: str) -> dict[str, Any]:
    gen_id = _clean(raw.get("generated_internal_id"))
    amt_raw = raw.get("Award Amount")
    try:
        amount = round(float(amt_raw), 2) if amt_raw is not None else None
    except (TypeError, ValueError):
        amount = None

    return {
        "internalId": gen_id or _clean(raw.get("internal_id")),
        "awardId": _clean(raw.get("Award ID")),
        "category": award_category,
        "recipientName": _clean(raw.get("Recipient Name")),
        "awardAmountUsd": amount,
        "awardingAgency": _clean(raw.get("Awarding Agency")),
        "awardingSubAgency": _clean(raw.get("Awarding Sub Agency")),
        "awardType": _clean(raw.get("Contract Award Type")),
        "startDate": _clean(raw.get("Start Date")),
        "endDate": _clean(raw.get("End Date")),
        "state": _clean(raw.get("Place of Performance State Code")),
        "description": _clean(raw.get("Description"), 1000),
        "awardUrl": f"https://www.usaspending.gov/award/{gen_id}" if gen_id else None,
    }
