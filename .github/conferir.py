"""Checks a new list of events before it is published. Usage: conferir.py new.json published.json"""
import json
import os
import re
import sys
from datetime import date, timedelta

MAX_BYTES = 300_000
MAX_EVENTS = 300
LOCALITY = re.compile(r"MT-(0[1-9]|[1-5]\d|6[0-8])")
EVENT_KEYS = {"source", "title", "place", "locality", "days", "from", "to", "time"}


def check(new, published, today):
    problems = []

    def text(value, where, size=160):
        if not isinstance(value, str) or not value.strip() or len(value) > size:
            problems.append(f"{where}: texto vazio ou longo demais")
        elif re.search(r"[<>\x00-\x1f\x7f]", value) or "http" in value.lower():
            problems.append(f"{where}: texto com código ou link")

    def day(value, where):
        try:
            return date.fromisoformat(value)
        except (TypeError, ValueError):
            problems.append(f"{where}: data inválida {value!r}")

    if set(new) != {"updated", "sources", "events"}:
        return ["o arquivo deve ter só updated, sources e events"]
    updated = day(new["updated"], "updated")
    if updated and abs((updated - today).days) > 1:
        problems.append("updated não é o dia de hoje")
    if published and updated and updated < date.fromisoformat(published["updated"]):
        problems.append("a lista é mais antiga que a publicada")

    for key, source in new["sources"].items():
        if set(source) != {"name", "url"}:
            problems.append(f"fonte {key}: deve ter só name e url")
            continue
        text(source["name"], f"fonte {key}", 60)
        if not re.fullmatch(r"https://[A-Za-z0-9.-]+\.[a-z]{2,}(/[^\s<>\"@]*)?", str(source["url"])) or len(source["url"]) > 300:
            problems.append(f"fonte {key}: link inválido")

    events = new["events"]
    if not 1 <= len(events) <= MAX_EVENTS:
        problems.append(f"{len(events)} eventos")
    seen = set()
    for number, event in enumerate(events, 1):
        where = f"evento {number} ({str(event.get('title'))[:40]})"
        if set(event) - EVENT_KEYS:
            problems.append(f"{where}: campos a mais {sorted(set(event) - EVENT_KEYS)}")
        text(event.get("title"), where)
        text(event.get("place"), where)
        if "time" in event:
            text(event["time"], where)
        if event.get("source") not in new["sources"]:
            problems.append(f"{where}: fonte desconhecida")
        if not LOCALITY.fullmatch(str(event.get("locality"))):
            problems.append(f"{where}: localidade inválida")
        if "days" in event:
            if "from" in event or "to" in event or not isinstance(event["days"], list) or not event["days"]:
                problems.append(f"{where}: use days, ou from e to")
                continue
            days = [day(value, where) for value in event["days"]]
        else:
            days = [day(event.get("from"), where), day(event.get("to"), where)]
        if None in days:
            continue
        if days != sorted(days):
            problems.append(f"{where}: datas fora de ordem")
        if days[-1] < today - timedelta(days=1):
            problems.append(f"{where}: já passou")
        if days[-1] > today + timedelta(days=400):
            problems.append(f"{where}: longe demais")
        same = (event.get("title"), event.get("place"), days[0])
        if same in seen:
            problems.append(f"{where}: repetido")
        seen.add(same)
    return problems


def main():
    if os.path.getsize(sys.argv[1]) > MAX_BYTES:
        sys.exit("Arquivo grande demais")
    with open(sys.argv[1], encoding="utf-8") as file:
        new = json.load(file)
    published = None
    if os.path.exists(sys.argv[2]):
        with open(sys.argv[2], encoding="utf-8") as file:
            published = json.load(file)
    problems = check(new, published, date.today())
    if problems:
        sys.exit("Lista recusada:\n" + "\n".join(problems))
    print(f"Lista aprovada: {len(new['events'])} eventos")


if __name__ == "__main__":
    main()
