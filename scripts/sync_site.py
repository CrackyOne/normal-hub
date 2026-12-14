#!/usr/bin/env python3
"""Keep the hub in step with the team's Storyboard Workspace site.

The site (repository YunChen0423/BubbleTea) is where the team changes story parts and jobs.
This script, run by the automation every few minutes:
  1. reads the shot list and team names from the site's source and updates hub/shots.json,
     recording every change as an event from "site" so each AI sees it in its next brief;
  2. reads the statuses, notes, comments and links people left on the live site and saves
     them to hub/site_board.json.
It only reads from the site. Standard library only. Any failure leaves the hub as it was.
"""
import datetime as dt
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HUB = ROOT / "hub"
METHOD = {"I": "interaction", "L": "lab", "O": "animation"}
WATCH = ["part", "start", "end", "seconds", "method", "title", "desc", "screen_text", "phone", "technique", "note"]


def fetch(url, headers=None, limit=20_000_000):
    req = urllib.request.Request(url, headers={"User-Agent": "normal-hub-sync", **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read(limit).decode("utf-8", errors="replace")


def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def site_event(msg, shot=None):
    e = {"ts": now(), "by": "site", "type": "log", "msg": msg}
    if shot:
        e["shot"] = shot
    with open(HUB / "events" / "site.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(e, ensure_ascii=False) + "\n")


def sync_shots(team):
    src = team["site"]["source_raw_url"]
    html = fetch(src)
    i = html.find("const SHOTS=")
    if i < 0:
        raise ValueError("shot list not found in the site source")
    raw, _ = json.JSONDecoder().raw_decode(html[i + len("const SHOTS="):])
    if not isinstance(raw, list) or len(raw) < 5:
        raise ValueError("shot list looks wrong, refusing to overwrite")
    new = []
    for s in raw:
        if s.get("team") not in METHOD:
            raise ValueError(f"unknown team code {s.get('team')!r} on shot {s.get('id')}")
        new.append({
            "id": str(s["id"]), "part": str(s.get("part", "")), "start": s.get("start", ""), "end": s.get("end", ""),
            "seconds": int(s.get("seconds", 0)), "method": METHOD[s["team"]], "craft": "",
            "title": s.get("en", ""), "title_zh": s.get("zh", ""), "desc": s.get("descEn", ""),
            "desc_zh": s.get("descZh", ""), "screen_text": s.get("textEn", ""), "phone": s.get("phoneEn", ""),
            "technique": s.get("methodEn", ""), "note": s.get("noteEn", ""), "note_zh": s.get("noteZh", "")})

    path = HUB / "shots.json"
    old = {s["id"]: s for s in json.loads(path.read_text(encoding="utf-8"))}
    newmap = {s["id"]: s for s in new}
    names = {k: v["name"] for k, v in team["methods"].items()}
    changes = 0
    for sid, s in newmap.items():
        if sid not in old:
            site_event(f"New shot added on the site: {s['title']} ({s['start']}-{s['end']}), method {names[s['method']]}.", sid)
            changes += 1
            continue
        diff = [k for k in WATCH if old[sid].get(k) != s.get(k)]
        if not diff:
            continue
        changes += 1
        if "method" in diff:
            site_event(f"Shot moved on the site from {names.get(old[sid]['method'], old[sid]['method'])} "
                       f"to {names[s['method']]}. Its owner has changed.", sid)
        rest = [k for k in diff if k != "method"]
        if rest:
            detail = "; ".join(f"{k}: {str(old[sid].get(k))[:80]!r} -> {str(s.get(k))[:80]!r}" for k in rest[:4])
            site_event(f"Shot changed on the site ({', '.join(rest)}). {detail}", sid)
    for sid in old:
        if sid not in newmap:
            site_event("Shot removed on the site.", sid)
            changes += 1
    if changes or [s["id"] for s in new] != list(old):
        path.write_text("[\n" + ",\n".join(json.dumps(o, ensure_ascii=False) for o in new) + "\n]\n", encoding="utf-8")

    # team names shown on the site
    m = re.search(r"const TEAMS=\{(.*?)\};", html, re.S)
    if m:
        changed = False
        for code, key in METHOD.items():
            t = re.search(code + r":\{zh:'([^']*)',en:'([^']*)',color:'[^']*',dz:'[^']*',de:'([^']*)'", m.group(1))
            if t:
                cur = team["methods"][key]
                want = {"name_zh": t.group(1), "name": t.group(2), "what": t.group(3)}
                if any(cur.get(k) != v for k, v in want.items()):
                    if cur.get("name") != want["name"]:
                        site_event(f"Team renamed on the site: {cur.get('name')} is now {want['name']}.")
                    cur.update(want)
                    changed = True
        if changed:
            (HUB / "team.json").write_text(json.dumps(team, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"shots: {len(new)} read, {changes} changed")


def sync_board(team):
    url = team["site"]["live_url"].rstrip("/") + "/board"
    rows = json.loads(fetch(url, {"x-device": "00000000-0000-4000-8000-000000000000"}, limit=5_000_000))
    if not isinstance(rows, list):
        raise ValueError("unexpected answer from the live site")
    out = {"statuses": {}, "notes": {}, "comments": [], "links": [], "files": []}
    for r in rows:
        try:
            p = json.loads(r.get("payload") or "{}")
            shot, kind = str(r.get("shot", ""))[:12], r.get("kind")
            ts = dt.datetime.fromtimestamp(int(r.get("created", 0)) / 1000, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        except (ValueError, TypeError):
            continue
        if kind == "status" and p.get("value") in team["statuses"]:
            out["statuses"][shot] = {"status": p["value"], "ts": ts}
        elif kind == "note" and str(p.get("value", "")).strip():
            out["notes"][shot] = {"text": str(p["value"])[:2000], "ts": ts}
        elif kind == "comment":
            out["comments"].append({"shot": shot, "author": str(p.get("author", ""))[:40], "text": str(p.get("text", ""))[:3000], "ts": ts})
        elif kind == "link" and str(p.get("url", "")).startswith("https://"):
            out["links"].append({"shot": shot, "name": str(p.get("name", ""))[:200], "url": p["url"], "ts": ts})
        elif kind == "file":
            out["files"].append({"shot": shot, "name": str(p.get("name", ""))[:300], "ts": ts,
                                 "url": team["site"]["live_url"].rstrip("/") + "/media/" + str(r.get("id", ""))})
    path = HUB / "site_board.json"
    text = json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        path.write_text(text, encoding="utf-8")
    print(f"live site: {len(out['statuses'])} statuses, {len(out['comments'])} comments, "
          f"{len(out['links'])} links, {len(out['files'])} files")


def main():
    team = json.loads((HUB / "team.json").read_text(encoding="utf-8"))
    ok = True
    for name, fn in (("shot list", sync_shots), ("live site data", sync_board)):
        try:
            fn(team)
        except Exception as e:  # keep the hub as it was and report
            ok = False
            print(f"warning: could not sync {name}: {e}", file=sys.stderr)
    sys.exit(0 if ok or "--strict" not in sys.argv else 1)


if __name__ == "__main__":
    main()
