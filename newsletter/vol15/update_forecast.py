#!/usr/bin/env python3
"""Refresh the Vol 15 San Antonio forecast block from the National Weather Service.

Usage (from anywhere):
  python3 /workspace/newsletter/vol15/update_forecast.py

Pulls the NWS 7-day forecast for downtown San Antonio (29.4241, -98.4936),
saves raw JSON to forecast_raw_YYYYMMDD.json, and rewrites the HTML between
<!-- FORECAST START --> and <!-- FORECAST END --> in TGR-Garden-Edition-Vol15.html
and in edit/stage_r9.html if those files exist.

Does not invent days the NWS has not published yet. Days with no data are left out
of the table, and the heading range ends on the last day shown (Round 13).
"""
from __future__ import annotations

import json, re, sys, urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

DIR = Path(__file__).resolve().parent
LAT, LON = 29.4241, -98.4936
UA = "ThatGardeningRealtor/1.0 (chris@getrealtytx.com)"
TZ = ZoneInfo("America/Chicago")
# Newsletter week for the Tuesday Dec 8 send: Tuesday Dec 8 through Monday Dec 14, 2026
WEEK_START = date(2026, 12, 8)
WEEK_DAYS = 7

def fetch(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/geo+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))

def icon_for(short: str, pop: int) -> str:
    s = (short or "").lower()
    if "thunderstorm" in s or pop >= 50:
        return "🌧️"
    if pop >= 20 and any(k in s for k in ("rain", "shower")):
        return "🌦️"
    if "partly sunny" in s or "partly cloudy" in s or "mostly sunny" in s:
        return "⛅"
    if "mostly cloudy" in s or "cloudy" in s:
        return "☁️"
    if "sunny" in s or "clear" in s:
        return "☀️"
    if pop >= 30:
        return "🌦️"
    return "⛅"

def parse_week(payload: dict) -> list[dict]:
    periods = payload.get("properties", {}).get("periods") or []
    by_day: dict[date, dict] = {}
    for p in periods:
        start = datetime.fromisoformat(p["startTime"]).astimezone(TZ)
        d = start.date()
        slot = by_day.setdefault(d, {"date": d, "high": None, "low": None, "pop": 0, "short": "", "flags": []})
        pop = (p.get("probabilityOfPrecipitation") or {}).get("value")
        if pop is None:
            pop = 0
        slot["pop"] = max(slot["pop"], int(pop))
        if p.get("isDaytime"):
            slot["high"] = p.get("temperature")
            slot["short"] = p.get("shortForecast") or slot["short"]
        else:
            slot["low"] = p.get("temperature")
            if not slot["short"]:
                slot["short"] = p.get("shortForecast") or ""
    rows = []
    for i in range(WEEK_DAYS):
        d = WEEK_START + timedelta(days=i)
        slot = by_day.get(d)
        if not slot or (slot["high"] is None and slot["low"] is None):
            rows.append({
                "date": d,
                "label": d.strftime("%a Dec %-d"),
                "icon": "",
                "high": None,
                "low": None,
                "pop": None,
                "coming": True,
                "flags": [],
                "tip": "",
            })
            continue
        coming_low = slot["low"] is None
        coming_high = slot["high"] is None
        flags = []
        tip = ""
        low = slot["low"]
        if low is not None and low <= 28:
            flags.append("hard freeze")
            tip = f"Hard freeze coming {d.strftime('%A')} night, down to {low}. Cover tender plants all the way to the ground."
        elif low is not None and low <= 32:
            flags.append("frost or freeze")
            tip = f"{d.strftime('%A')} night looks like a frost or freeze, down to {low}. Cover the tender ones."
        elif low is not None and low <= 36:
            tip = f"{d.strftime('%A')} night gets down to {low}, so have a tarp ready for the tender ones."
        rows.append({
            "date": d,
            "label": d.strftime("%a Dec %-d"),
            "icon": icon_for(slot["short"], slot["pop"]),
            "high": slot["high"],
            "low": slot["low"],
            "pop": slot["pop"],
            "coming": coming_high and coming_low,
            "coming_low": coming_low and not coming_high,
            "flags": flags,
            "tip": tip,
            "short": slot["short"],
        })
    return rows

def source_line(pulled: datetime) -> str:
    # "Source: National Weather Service, pulled Dec 5, 2026, 1:57 AM CT"
    return ("Source: National Weather Service, pulled "
            + pulled.strftime("%b %-d, %Y, %-I:%M %p CT"))

def temp_pair(row: dict) -> str:
    if row.get("coming"):
        return "forecast coming"
    high = f"{row['high']}&deg;" if row["high"] is not None else "forecast coming"
    if row.get("coming_low") or row["low"] is None:
        low = "forecast coming"
        return f"high {high}, low {low}"
    return f"{row['high']}&deg; / {row['low']}&deg;"

def rain_cell(row: dict) -> str:
    if row.get("coming") or row.get("pop") is None:
        return ""
    return f"{row['pop']}% rain"

def drop_no_data(rows: list[dict]) -> list[dict]:
    """Round 13: leave out any day the NWS has no numbers for (no high and no low),
    so the table never shows a "forecast coming" row. The heading range then runs
    from the first day shown to the last day shown."""
    return [r for r in rows if not r.get("coming")]

def range_line(rows: list[dict] | None = None) -> str:
    if rows:
        a = rows[0]["date"]
        b = rows[-1]["date"]
    else:
        a = WEEK_START
        b = WEEK_START + timedelta(days=WEEK_DAYS - 1)
    return f"{a.strftime('%A')}, {a.strftime('%B')}&nbsp;{a.day} through {b.strftime('%A')}, {b.strftime('%B')}&nbsp;{b.day}"

def build_html(rows: list[dict], pulled: datetime) -> str:
    tips = [r["tip"] for r in rows if r.get("tip")]
    # one short tip line if any cold night shows up
    tip_html = ""
    if tips:
        tip_html = (
            '<p style="font-size:15px;line-height:1.65;color:#4a4a44;margin:12px 0 0 0;text-align:center;text-wrap:balance;">'
            + tips[0] + "</p>"
        )
    day_rows = []
    for r in rows:
        flag = ""
        if "hard freeze" in r["flags"]:
            flag = '<br><span style="font-size:12px;font-weight:700;color:#8a2a1a;white-space:nowrap;">Hard freeze. Cover tender plants.</span>'
        elif "frost or freeze" in r["flags"]:
            flag = '<br><span style="font-size:12px;font-weight:700;color:#8a2a1a;white-space:nowrap;">Frost or freeze. Cover tender plants.</span>'
        temps = temp_pair(r)
        rain = rain_cell(r)
        icon = r["icon"] or "&nbsp;"
        if r.get("coming"):
            right = '<span style="color:#7a7a72;">forecast coming</span>'
        elif r.get("coming_low"):
            hi = f"{r['high']}&deg;" if r['high'] is not None else "forecast coming"
            right = f'<span style="white-space:nowrap;">high {hi}</span>'
            if rain:
                right += f'&nbsp;&nbsp;<span style="white-space:nowrap;">{rain}</span>'
            right += '<br><span style="color:#7a7a72;">low: forecast coming</span>'
        else:
            right = (f'<span style="white-space:nowrap;">{temps}</span>'
                     + (f'&nbsp;&nbsp;<span style="white-space:nowrap;">{rain}</span>' if rain else ""))
        day_rows.append(
            '<tr>'
            f'<td valign="top" style="padding:8px 6px 8px 0;border-bottom:1px solid #e4e4dc;font-family:Arial,sans-serif;font-size:14px;font-weight:700;color:#1a2e10;white-space:nowrap;">{r["label"]}</td>'
            f'<td valign="top" align="center" style="padding:8px 6px;border-bottom:1px solid #e4e4dc;font-size:18px;line-height:1.2;width:36px;">{icon}</td>'
            f'<td valign="top" style="padding:8px 0 8px 6px;border-bottom:1px solid #e4e4dc;font-family:Arial,sans-serif;font-size:14px;line-height:1.45;color:#4a4a44;">{right}{flag}</td>'
            '</tr>'
        )
    inner = (
        '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="width:100%;">'
        '<tr><td bgcolor="#f4f8ec" class="force-light-bg2" style="padding:18px 16px 16px 16px;border-radius:10px;">'
        '<p style="font-family:Arial,sans-serif;font-size:11px;letter-spacing:2px;text-transform:uppercase;color:#6a8f2e;font-weight:700;margin:0 0 4px 0;text-align:center;">This Week</p>'
        '<p style="font-family:Arial,sans-serif;font-size:20px;font-weight:800;color:#1a2e10;margin:0 0 4px 0;line-height:1.25;text-align:center;">San Antonio Forecast</p>'
        '<p style="font-size:13px;line-height:1.5;color:#7a7a72;margin:0 0 12px 0;text-align:center;">' + range_line(rows) + '</p>'
        '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="width:100%;">'
        + "".join(day_rows)
        + "</table>"
        + tip_html
        + '<p style="font-size:12px;line-height:1.6;color:#888888;margin:12px 0 0 0;text-align:center;text-wrap:pretty;">'
        + source_line(pulled)
        + "</p>"
        "</td></tr></table>"
    )
    return (
        "<!-- FORECAST START -->\n"
        '  <tr>\n'
        '    <td class="mob-pad" style="padding:8px 36px 24px 36px;">\n'
        f"      {inner}\n"
        "    </td>\n"
        "  </tr>\n"
        "  <!-- DIVIDER -->\n"
        '  <tr><td class="mob-pad" style="padding:0 36px;"><table width="100%" cellpadding="0" cellspacing="0"><tr><td style="border-top:1px solid #e4e4dc;font-size:0;line-height:0;">&nbsp;</td></tr></table></td></tr>\n'
        "<!-- FORECAST END -->"
    )

def print_table(rows: list[dict], pulled: datetime) -> None:
    print(f"Pulled {pulled.strftime('%b %-d, %Y, %-I:%M %p CT')}")
    print(f"{'Day':<14} {'Icon':<4} {'High':<6} {'Low':<16} {'Rain':<8} Flags")
    for r in rows:
        high = str(r["high"]) if r.get("high") is not None else "—"
        if r.get("coming"):
            low = "forecast coming"
            high = "—"
            rain = "—"
        elif r.get("coming_low") or r.get("low") is None:
            low = "forecast coming"
            rain = f"{r['pop']}%" if r.get("pop") is not None else "—"
        else:
            low = str(r["low"])
            rain = f"{r['pop']}%"
        print(f"{r['label']:<14} {r['icon'] or '—':<4} {high:<6} {low:<16} {rain:<8} {', '.join(r['flags']) or '—'}")
        if r.get("tip"):
            print(f"  tip: {r['tip']}")
    print(source_line(pulled))

def patch_file(path: Path, block: str) -> bool:
    if not path.exists():
        return False
    text = path.read_text()
    new, n = re.subn(
        r"<!-- FORECAST START -->.*?<!-- FORECAST END -->",
        block,
        text,
        count=1,
        flags=re.S,
    )
    if n != 1:
        print(f"skip {path.name}: forecast markers not found ({n})")
        return False
    path.write_text(new)
    print(f"updated {path}")
    return True

def main() -> int:
    print("GET", f"https://api.weather.gov/points/{LAT},{LON}")
    pts = fetch(f"https://api.weather.gov/points/{LAT},{LON}")
    url = (pts.get("properties") or {}).get("forecast")
    if not url:
        print("No forecast URL in points response", file=sys.stderr)
        return 1
    print("GET", url)
    data = fetch(url)
    pulled = datetime.now(TZ)
    stamp = pulled.strftime("%Y%m%d")
    raw_path = DIR / f"forecast_raw_{stamp}.json"
    raw_path.write_text(json.dumps(data, indent=2))
    print("saved", raw_path)
    rows = drop_no_data(parse_week(data))
    print_table(rows, pulled)
    block = build_html(rows, pulled)
    # Write a snippet for other scripts
    (DIR / "edit" / "forecast_block.html").parent.mkdir(exist_ok=True)
    (DIR / "edit" / "forecast_block.html").write_text(block + "\n")
    for name in ("TGR-Garden-Edition-Vol15.html", "TGR-Garden-Edition-Vol15-newprice.html", "edit/stage_r12_fallback.html", "edit/stage_r12_newprice.html", "edit/stage_r11.html", "edit/stage_r10.html", "edit/stage_r9.html"):
        patch_file(DIR / name, block)
    return 0

if __name__ == "__main__":
    sys.exit(main())
