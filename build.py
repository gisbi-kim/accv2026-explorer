"""Build ACCV 2026 public paper metadata and audit repeat poster appearances."""

import argparse
import json
import re
from collections import Counter
from pathlib import Path

import requests
from bs4 import BeautifulSoup


PROGRAMME = "https://accv2026.org/conference-program/"
ACCEPTED = "https://accv2026.org/accepted-papers/"

# Public awards page https://accv2026.org/awards/ checked on 2026-12-27.
# Pair the programme IDs with short title checks to detect a changed source.
AWARDS = {
    "1200": ("DGSfM:", "Best Paper Award"),
    "750": ("Beyond Pairwise Repulsion:", "Best Paper Honorable Mention"),
    "396": ("CoRSA:", "Best Student Paper Award"),
    "714": ("VIREO:", "Best Student Paper Honorable Mention"),
}

# Programme booklet, p. 15, Program at a Glance.
ROOMS = {"Oral": "Main Hall, 6F", "Poster": "Event Hall, 3F"}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def load(url, local):
    if local:
        raw = local.read_bytes()
    else:
        response = requests.get(url, timeout=45)
        response.raise_for_status()
        raw = response.content
    return BeautifulSoup(raw.decode("utf-8"), "html.parser")


def text(node):
    return " ".join(node.get_text(" ", strip=True).split())


def read_programme(soup):
    records = {}
    posters = set()
    for day in soup.select("main .day"):
        date = 15 + int(day["id"].split("-")[1])
        check(f"December {date}, 2026" in text(day.select_one(".day-heading")), date)
        for session in day.select("article.session"):
            kind, number = session["id"].split("-")
            kind = kind.title()
            code = kind[0] + number
            heading = text(session.select_one("h3"))
            check(heading.startswith(f"{kind} session {number}"), heading)
            name = heading.split(": ", 1)[-1]
            period = text(session.select_one(".eyebrow")).split(" · ")[0]
            check(re.fullmatch(r"\d\d:\d\d–\d\d:\d\d", period), period)
            for item in session.select("li.paper"):
                paper_id, presentation = item["data-id"], item["data-presentation-id"]
                # Strip the code from the full line, even when the HTML wraps the
                # title in the ID span as it does for P2-18.
                line = text(item.select_one(".paper-title"))
                check(line.startswith(presentation + " "), line)
                title = line.removeprefix(presentation).strip()
                authors = [a.strip() for a in text(item.select_one(".paper-authors")).split(";")]
                check(paper_id.isdigit() and title and all(authors), paper_id)
                check(re.fullmatch(r"[OP]\d+-\d+", presentation), presentation)
                if kind == "Poster":
                    check(paper_id not in posters, paper_id)
                    posters.add(paper_id)
                if paper_id in records:
                    # Every oral paper also appears in that day's poster session.
                    previous = records[paper_id]
                    check(kind == "Poster" and previous["type"] == "Oral" and
                          previous["date"] == f"2026-12-{date}" and previous["title"] == title
                          and previous["authors"] == authors and
                          previous["presentation"] == presentation, paper_id)
                    previous["poster"] = f"{heading} · {period} · {ROOMS[kind]}"
                    continue
                check(presentation.startswith(code + "-"), presentation)
                paper = {
                    "id": paper_id,
                    "title": title,
                    "authors": authors,
                    "session": name,
                    "code": code,
                    "presentation": presentation,
                    "date": f"2026-12-{date}",
                    "time": period,
                    "room": ROOMS[kind],
                    "type": kind,
                    "url": PROGRAMME + "#" + session["id"],
                }
                if paper_id in AWARDS:
                    prefix, label = AWARDS[paper_id]
                    check(title.startswith(prefix), paper_id)
                    paper["award"] = label
                records[paper_id] = paper
    check(posters == records.keys(), "Every paper must have a poster entry")
    check(len(soup.select("main .paper")) == 409, "Programme size changed")
    check(AWARDS.keys() <= records.keys(), "Missing award")
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--programme", type=Path, help="Saved official programme HTML")
    parser.add_argument("--accepted", type=Path, help="Saved official accepted-papers HTML")
    args = parser.parse_args()
    programme = read_programme(load(PROGRAMME, args.programme))
    accepted = load(ACCEPTED, args.accepted)
    ids = {text(node) for node in accepted.select(".accepted-paper-number")}
    check(len(ids) == 378 and programme.keys() <= ids, "Check accepted-paper list")
    check(ids - programme.keys() == {"251", "367", "522", "659", "902"}, "List changed")
    papers = list(programme.values())
    for key in ["presentation", "title"]:
        check(len({p[key].casefold() for p in papers}) == 373, f"Repeated or missing {key}")
    counts = Counter(p["type"] for p in papers)
    check(counts == {"Oral": 36, "Poster": 337}, counts)
    check(sum("poster" in p for p in papers) == 36, "Repeated posters")
    check(len({p["code"] for p in papers}) == 12, "Session count")
    payload = json.dumps(papers, ensure_ascii=False, indent=2) + "\n"
    check("\ufffd" not in payload and ".pdf" not in payload.lower(), "Unexpected text")
    Path(__file__).with_name("data.json").write_text(payload, encoding="utf-8", newline="\n")
    print(f"{len(papers)} unique papers, {counts['Oral']} oral, {counts['Poster']} poster only")


if __name__ == "__main__":
    main()
