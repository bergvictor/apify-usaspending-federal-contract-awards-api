"""Apify Actor entry point for USASpending.gov Federal Contract Awards & Prime Winners."""
from __future__ import annotations

from typing import Any

import httpx
from apify import Actor

from .parser import FIELDS, build_filters, normalize_award

USA_URL = "https://api.usaspending.gov/api/v2/search/spending_by_award/"
HEADERS = {
    "User-Agent": "VimplementUSASpendingAPI/1.0 (+https://apify.com/vimplement)",
    "Accept": "application/json",
    "Content-Type": "application/json",
}
SEEN_KEY = "SEEN_USASPENDING_IDS"


async def main() -> None:
    async with Actor:
        inp = await Actor.get_input() or {}
        award_category = str(inp.get("awardCategory") or "contracts").strip().lower()
        keywords = [str(k).strip() for k in (inp.get("keywords") or []) if str(k).strip()]
        naics_codes = [str(n).strip() for n in (inp.get("naicsCodes") or []) if str(n).strip()]
        recipient_name = str(inp.get("recipientName") or "").strip()
        agency = str(inp.get("agency") or "").strip()
        min_amt = max(0.0, float(inp.get("minAwardAmountUsd", 0) or 0))
        days_back = max(7, min(730, int(inp.get("daysBack", 90))))
        only_new = bool(inp.get("onlyNew", False))
        state_store_name = str(inp.get("stateStoreName") or "usaspending-seen").strip() or "usaspending-seen"
        max_results = max(1, min(500, int(inp.get("maxResults", 25))))

        seen_store = None
        seen_ids: set[str] = set()
        if only_new:
            seen_store = await Actor.open_key_value_store(name=state_store_name)
            prev = await seen_store.get_value(SEEN_KEY)
            if isinstance(prev, list):
                seen_ids = {str(x) for x in prev}

        filters = build_filters(
            award_category=award_category,
            keywords=keywords,
            naics_codes=naics_codes,
            recipient_name=recipient_name,
            agency=agency,
            min_award_amount_usd=min_amt,
            days_back=days_back,
        )

        final_rows: list[dict[str, Any]] = []
        local_seen: set[str] = set()
        page_size = min(100, max(25, max_results))
        max_pages = min(8, (max_results // page_size) + 2)

        async with httpx.AsyncClient(headers=HEADERS, timeout=22.0) as client:
            for page in range(1, max_pages + 1):
                if len(final_rows) >= max_results:
                    break
                payload_req = {
                    "fields": FIELDS,
                    "filters": filters,
                    "limit": page_size,
                    "page": page,
                    "sort": "Award Amount",
                    "order": "desc",
                }
                try:
                    r = await client.post(USA_URL, json=payload_req)
                    r.raise_for_status()
                    data = r.json()
                except Exception as exc:
                    Actor.log.warning(f"USASpending API error (page={page}): {exc}")
                    break

                results = data.get("results") or []
                if not results:
                    break

                for raw in results:
                    row = normalize_award(raw, award_category)
                    uid = str(row.get("internalId") or row.get("awardId") or "")
                    if not uid or uid in local_seen or (only_new and uid in seen_ids):
                        continue
                    local_seen.add(uid)
                    final_rows.append(row)
                    if len(final_rows) >= max_results:
                        break

                if not (data.get("page_metadata") or {}).get("hasNext"):
                    break

        if final_rows:
            await Actor.push_data(final_rows)
            try:
                await Actor.charge(event_name="award-extracted", count=len(final_rows))
            except Exception:
                pass
            if only_new and seen_store is not None:
                seen_ids.update(str(r.get("internalId") or r.get("awardId")) for r in final_rows if r.get("internalId") or r.get("awardId"))
                await seen_store.set_value(SEEN_KEY, sorted(seen_ids)[-5000:])

        total_usd = round(sum((r.get("awardAmountUsd") or 0.0) for r in final_rows), 2)
        await Actor.set_value(
            "OUTPUT",
            {
                "ok": len(final_rows),
                "total": len(final_rows),
                "totalAwardAmountUsd": total_usd,
                "awardCategory": award_category,
                "onlyNew": only_new,
            },
        )
