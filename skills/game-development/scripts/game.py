#!/usr/bin/env python3
"""Read only the relevant part of a game production reference. No network or third-party packages."""
import argparse
import collections
import json
import math
from pathlib import Path
import re
import sys
import unicodedata

REF = Path(__file__).resolve().parents[1] / "references"
BOOK = json.loads((REF / "fieldbook.json").read_text(encoding="utf-8"))
ENTRIES = {e["id"]: e for e in BOOK["entries"]}
ROUTES = json.loads((REF / "workflows.json").read_text(encoding="utf-8"))
FLOWS = {r["slug"]: r for r in ROUTES}
LINKS = collections.defaultdict(list)
for slug, route in FLOWS.items():
    for _, _, group in route["steps"]:
        for eid in group.split():
            if slug not in LINKS[eid]:
                LINKS[eid].append(slug)
HINTS = [s.split("\t") for s in (REF / "symptoms.tsv").read_text(encoding="utf-8").splitlines() if s]
STOP = set("a an and are as at be but by can do fix for from game games help how i if in into is it its make me my of on or our please should so that the their there this to us use want when where which while why with would you your".split())


def normalize(text):
    text = unicodedata.normalize("NFKD", text.lower()).replace("colour", "color")
    text = text.replace("a*", "a star").replace("’", "").replace("'", "")
    return " ".join(re.findall(r"[a-z0-9]+", text))


def terms(text):
    return set(normalize(text).split()) - STOP


def phrase_in(phrase, text):
    return " " + phrase + " " in " " + text + " "


def rank(query):
    """Treat symptom rules as boosts. Exact identifiers and names retain priority."""
    q = normalize(query)
    tokens = terms(query)
    if not q:
        return [], []
    escores, fscores = collections.Counter(), collections.Counter()
    for slug, group, variants in HINTS:
        matched = [normalize(v) for v in variants.split("|") if phrase_in(normalize(v), q)]
        if matched:
            weight = 24 + max(len(s.split()) for s in matched) * 11
            fscores[slug] += weight
            for order, eid in enumerate(group.split()):
                escores[eid] += weight * (1 - 0.145 * order)
    fields = {}
    freq = collections.Counter()
    for eid, e in ENTRIES.items():
        parts = [terms(e[k]) for k in ("title", "aliases", "section", "method", "decision", "test")]
        parts.append(terms(" ".join(BOOK["sources"][k]["title"] for k in e["references"])))
        fields[eid] = parts
        freq.update(set.union(*parts))
    for eid, e in ENTRIES.items():
        title = normalize(e["title"])
        score = 0
        if eid.lower() in q.split() or title == q:
            score += 1000
        elif phrase_in(q, title) and tokens:
            score += 38
        for t in tokens:
            w = math.log1p(len(ENTRIES) / (freq[t] + 1))
            for part, factor in zip(fields[eid], (4.8, 3.5, 1.65, 1.15, 1.1, 0.9, 0.65)):
                if t in part:
                    score += w * factor
                    break
        if score:
            escores[eid] += score
    for slug, flow in FLOWS.items():
        ft = normalize(flow["title"] + " " + slug)
        score = 8 * len(tokens & terms(ft)) + 2 * len(tokens & terms(flow["trigger"]))
        if normalize(slug) == q:
            score += 240
        if score:
            fscores[slug] += score
    for eid, score in escores.most_common(6):
        for slug in LINKS[eid]:
            fscores[slug] += score * 0.4 / math.sqrt(len(LINKS[eid]))
    return [k for k, _ in escores.most_common()], [k for k, _ in fscores.most_common()]


def related_recipes(ids):
    """Point to short practical worked examples via the entry IDs in recipe headings."""
    for line in (REF / "gameplay-choices.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## ") and " · " in line:
            heading, group = line[3:].split(" · ", 1)
            overlap = sum((6-index) for index,key in enumerate(ids[:5]) if key in group.split())
            if overlap >= 4:
                yield overlap, heading


def sources(ids):
    for k in dict.fromkeys(ids):
        s = BOOK["sources"][k]
        print(f"  [{k}] {s['title']} ({s['edition']}) {s['url']}")


def show(ids, links=False, checks=False):
    for key in ids:
        e = ENTRIES[key]
        print(f"\n{key} · {e['title']}")
        if not checks:
            print(e["method"])
            print("Choice —", e["decision"])
        print(("- [ ] " if checks else "Test — ") + e["test"])
        if not checks:
            print("Flows —", ", ".join(LINKS[key]))
            if links:
                sources(e["references"])
            else:
                print("Sources —", " ".join(e["references"]))


def flow(r, links=False, checks=False):
    print(f"\n{r['slug']} · {r['title']}\n{r['trigger']}")
    refs = []
    for n, (owner, action, ids) in enumerate(r["steps"], 1):
        lead = "- [ ]" if checks else str(n) + "."
        print(f"{lead} {owner} — {action} [{ids}]")
        refs.extend(k for eid in ids.split() for k in ENTRIES[eid]["references"])
    print("Accept when —", r["gate"])
    print("Recovery —", r["recover"])
    if links:
        sources(refs)


def validate():
    def require(ok, label):
        if not ok:
            raise ValueError("Broken reference or invariant — " + label)
    require(len(ENTRIES) == len(BOOK['entries']) and len(ROUTES) == len(FLOWS), 'duplicate ID')
    require(set(ENTRIES) == set(LINKS), 'workflow coverage')
    require({k for k, _, _ in HINTS} == set(FLOWS), 'symptom coverage')
    for s, ids, hints in HINTS:
        require(set(ids.split()) <= ENTRIES.keys() and hints, s)
    src = BOOK["sources"]
    require({i for e in ENTRIES.values() for i in e['references']} == set(src), "bibliography")
    require(all(v['url'].startswith('https://') and v['title'] for v in src.values()), 'source format')
    for e in ENTRIES.values():
        require(e["section"] in BOOK["chapters"][e["chapter"]-1]["sections"], e["id"])
        require(all(e[k] for k in ("method", "decision", "test", "references")), e["id"])
    for r in ROUTES:
        require(all(r[k] for k in ('trigger', 'steps', 'gate', 'recover')),r["slug"])
    for r in BOOK['guides']:
        for step in r['steps']:
            require(set(step['entries']) <= ENTRIES.keys(), r['title'])
    for r in BOOK["studios"] + BOOK["research"]:
        require(set(r['entries']) <= ENTRIES.keys() and set(r['references']) <= src.keys(),r['title'])
    print(f"OK · {len(ENTRIES)} entries · {len(src)} source records · {len(FLOWS)} workflows · "
          f"{sum(len(f['steps']) for f in ROUTES)} steps · {len(BOOK['guides'])} guides · {BOOK['cutoff']}")


def main():
    p = argparse.ArgumentParser(description=__doc__, epilog="Use brief for a symptom, show for entry IDs and flow for a handoff sequence. Curation is a starting point. Verify the fit against the project.")
    p.add_argument("action", choices=["brief", "search", "show", "flow", "guide", "studio", "research", "chapter", "source", "audit"])
    p.add_argument("query", nargs="*", help="English keywords, entry IDs, a workflow slug or an index number")
    p.add_argument("-n", "--limit", type=int, help="result count, default 3 for brief, 10 for search")
    p.add_argument("--links", action="store_true", help="include full source URLs")
    p.add_argument("--checks", action="store_true", help="format entry tests or workflow steps as a checklist")
    a = p.parse_args()
    action, query = a.action, " ".join(a.query).strip()
    if a.limit is not None and a.limit < 1:
        p.error("limit must be positive")
    if action == "audit":
        validate()
    elif action in ("brief","search"):
        if not query:
            p.error("describe one problem, goal or technique")
        ids, slugs = rank(query)
        limit = a.limit or (3 if action == "brief" else 10)
        if not (ids or slugs):
            print("No match. Try a technical term, entry ID or list workflows with 'flow'.")
            return
        for s in slugs[:3]:
            print(f"Route · {s} — {FLOWS[s]['title']}")
        if action == "brief":
            for _, heading in sorted(related_recipes(ids), reverse=True)[:2]:
                print("Recipe · references/gameplay-choices.md →", heading)
            if slugs:
                f = FLOWS[slugs[0]]
                print("Workflow gate —",f["gate"])
                print("If it fails —",f["recover"])
            show(ids[:limit], a.links, a.checks)
        else:
            for i in ids[:limit]:
                e = ENTRIES[i]
                print(f"{i} · {e['title']} / {e['section']}")
    elif action in ("show","source"):
        ids = query.replace(",", " ").upper().split()
        d = ENTRIES if action == "show" else BOOK["sources"]
        if not ids or not all(i in d for i in ids):
            p.error("supply valid IDs such as C21 L54 for show or B001 for source")
        if action == "show":
            show(ids, a.links, a.checks)
        else:
            sources(ids)
    elif action == "flow":
        if not query:
            for s, f in FLOWS.items():
                print(s, "·", f["title"])
        elif query in FLOWS:
            flow(FLOWS[query], a.links, a.checks)
        elif query.upper() in LINKS:
            for s in LINKS[query.upper()]:
                print(s, "·", FLOWS[s]["title"])
        else:
            p.error("unknown route. Run flow without a name to list workflow slugs")
    else:
        items = BOOK[dict(guide="guides",studio="studios",research="research",chapter="chapters")[action]]
        if not query:
            for n, v in enumerate(items,1):
                print(n, "·", v.get("label",""), v.get("title", v.get("name")))
            return
        if not query.isdecimal() or not 1 <= int(query) <= len(items):
            p.error(f"choose an index from 1 to {len(items)}")
        r = items[int(query)-1]
        if action == 'chapter':
            print(r["name"],"·",r["scope"])
            for i, e in ENTRIES.items():
                if e["chapter"] == int(query):
                    print(i,e['title'])
        elif action == "guide":
            print(r['title'],r["intro"],sep="\n")
            ids = []
            for s in r["steps"]:
                print(s["label"],"—",s["body"],"["+" ".join(s["entries"])+"]")
                ids += s["entries"]
            if a.links:
                sources(k for i in ids for k in ENTRIES[i]["references"])
        else:
            print(r['label'],r['title'],r['body']," ".join(r['entries']),sep="\n")
            sources(r['references'])


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError) as err:
        sys.exit(str(err))
