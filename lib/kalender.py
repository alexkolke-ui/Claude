"""Veröffentlichungskalender des Kanals aus der YouTube Data API: was ist wann geplant/erschienen, welche Slots sind frei.

Usage:
  python3 -m lib.kalender                 # nächste 60 Tage: belegte Slots (Europe/Berlin)
  python3 -m lib.kalender 90 --frei       # zusätzlich freie Standard-Slots (Mo/Do 17:30 lang, täglich 17:00 Short)
"""
import datetime as dt
import re
import sys
from zoneinfo import ZoneInfo

from .youtube import _api, access_token

BER = ZoneInfo("Europe/Berlin")
API = "https://www.googleapis.com/youtube/v3/"


def _dur(iso):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0)
    return h * 3600 + mi * 60 + s


def videos(token=None):
    """Alle Uploads (Upload-Playlist + Suche nach eigenen Videos): dict(id, title, when (Berlin), status, short ≤ 62 s)."""
    token = token or access_token()
    up = _api("GET", API + "channels?part=contentDetails&mine=true", token=token)["items"][0]
    pl = up["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, page = [], ""
    while True:
        r = _api("GET", API + f"playlistItems?part=contentDetails&maxResults=50&playlistId={pl}{page}", token=token)
        ids += [i["contentDetails"]["videoId"] for i in r["items"]]
        if "nextPageToken" not in r:
            break
        page = "&pageToken=" + r["nextPageToken"]
    page = ""
    while True:   # uploads playlist can lag/miss scheduled videos -> also search own videos (100 units/page)
        r = _api("GET", API + f"search?part=id&forMine=true&type=video&maxResults=50{page}", token=token)
        ids += [i["id"]["videoId"] for i in r.get("items", []) if i["id"].get("videoId")]
        if "nextPageToken" not in r:
            break
        page = "&pageToken=" + r["nextPageToken"]
    ids = list(dict.fromkeys(ids))
    out, seen = [], set()
    for i in range(0, len(ids), 50):
        r = _api("GET", API + "videos?part=snippet,status,contentDetails&id=" + ",".join(ids[i:i + 50]), token=token)
        for v in r["items"]:
            if v["id"] in seen:
                continue
            seen.add(v["id"])
            st = v["status"]
            when = st.get("publishAt") or v["snippet"]["publishedAt"]
            t = dt.datetime.fromisoformat(when.replace("Z", "+00:00")).astimezone(BER)
            out.append(dict(id=v["id"], title=v["snippet"]["title"], when=t, status=st["privacyStatus"],
                            scheduled=bool(st.get("publishAt")), short=_dur(v["contentDetails"]["duration"]) <= 62))
    return sorted(out, key=lambda x: x["when"])


def free_slots(vs, days=60, start=None):
    """Freie Standard-Slots: Langvideo Mo/Do 17:30, Short täglich außer Do 17:00 (Fr 17:00 = freie Formate)."""
    start = start or dt.datetime.now(BER)
    taken = {(v["when"].date(), v["when"].strftime("%H:%M")) for v in vs}
    free = []
    for k in range(1, days + 1):
        day = (start + dt.timedelta(days=k)).date()
        if day.weekday() in (0, 3) and (day, "17:30") not in taken:
            free.append((day, "17:30", "lang"))
        if day.weekday() != 3 and (day, "17:00") not in taken:      # donnerstags kein Short neben dem Langvideo
            free.append((day, "17:00", "short"))
    return free


if __name__ == "__main__":
    days = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 60
    now = dt.datetime.now(BER)
    vs = videos()
    print(f"Geplant/erschienen ab heute (+{days} Tage):")
    for v in vs:
        if now - dt.timedelta(days=1) <= v["when"] <= now + dt.timedelta(days=days):
            kind = "SHORT" if v["short"] else "LANG "
            flag = "geplant" if v["scheduled"] else v["status"]
            print(f"  {v['when']:%a %d.%m. %H:%M}  {kind}  {flag:8}  {v['id']}  {v['title'][:70]}")
    if "--frei" in sys.argv:
        print("\nFreie Standard-Slots:")
        for day, hhmm, kind in free_slots(vs, days):
            print(f"  {day:%a %d.%m.} {hhmm}  {kind}")
