#!/usr/bin/env python3
"""arxiv2bib.py -- article agent (Phase D helper).

Builds biblatex entries ONLY from online metadata, never from memory:
  * arXiv API  (title, authors, year, DOI, journal_ref)   https://export.arxiv.org/api/query?id_list=<id>
  * Crossref   (journal, volume, pages/article number)     https://api.crossref.org/works/<doi>
The URLs actually queried are written into each entry's `annotation` field (not printed).

Usage: arxiv2bib.py KEY=ARXIVID [KEY=ARXIVID ...]   (prints entries to stdout; append to refs.bib after reading)
       arxiv2bib.py KEY=doi:10.xxxx/yyyy           (Crossref only, for pre-arXiv papers)
Entries whose arXiv metadata has no DOI are written as @online/@misc preprints with eprint only.
"""
import datetime, json, sys, time, urllib.error, urllib.parse, urllib.request, xml.etree.ElementTree as ET

NS = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
TODAY = datetime.date.today().isoformat()


def get(url, tries=6):
    req = urllib.request.Request(url, headers={"User-Agent": "article-bib-check/1.0"})
    for k in range(tries):
        try:
            return urllib.request.urlopen(req, timeout=60).read()
        except urllib.error.HTTPError as ex:
            if ex.code in (429, 503) and k < tries - 1:
                time.sleep(15 * (k + 1)); continue
            raise


def tex(s):
    import html, re as _re
    s = " ".join(html.unescape(s).split())
    parts = _re.split(r"(\$[^$]*\$)", s)          # leave inline maths untouched
    if len(parts) > 1:
        return "".join(p if p.startswith("$") else (" " if p[:1] == " " else "") + tex(p) + (" " if p[-1:] == " " else "") for p in parts)
    for a, b in (("Λ", r"{$\Lambda$}"), ("σ", r"{$\sigma$}"), ("α", r"{$\alpha$}"), ("Ω", r"{$\Omega$}"), ("μ", r"{$\mu$}"),
                 ("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#")):
        s = s.replace(a, b)
    return s


def name_bib(n):  # "Stacy S. McGaugh" -> "McGaugh, Stacy S."
    parts = n.split()
    if len(parts) == 1:
        return n
    particles = {"de", "del", "van", "von", "der", "den", "la", "le", "di", "da"}
    i = len(parts) - 1
    while i > 1 and parts[i - 1].lower() in particles:
        i -= 1
    return " ".join(parts[i:]) + ", " + " ".join(parts[:i])


def crossref(doi):
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi)
    m = json.loads(get(url))["message"]
    return url, m


def from_arxiv(key, aid):
    url = "https://export.arxiv.org/api/query?id_list=" + aid
    root = ET.fromstring(get(url))
    e = root.find("a:entry", NS)
    if e is None or e.find("a:title", NS) is None:
        return f"% {key}: arXiv {aid} NOT FOUND -- [UNVERIFIED]\n"
    title = tex(e.find("a:title", NS).text)
    authors = [name_bib(a.find("a:name", NS).text.strip()) for a in e.findall("a:author", NS)]
    year = e.find("a:published", NS).text[:4]
    doi_el = e.find("arxiv:doi", NS)
    checked = [url]
    f = {"author": " and ".join(authors), "title": "{" + title + "}", "eprint": aid, "eprinttype": "arxiv"}
    if doi_el is not None:
        doi = doi_el.text.strip()
        try:
            curl, m = crossref(doi)
            checked.append(curl)
            f["journaltitle"] = tex((m.get("container-title") or [""])[0])
            if m.get("volume"):
                f["volume"] = m["volume"]
            pg = m.get("page") or m.get("article-number")
            if pg:
                f["pages"] = pg.replace("-", "--")
            y = (m.get("published-print") or m.get("published-online") or m.get("issued"))["date-parts"][0][0]
            f["date"] = str(y)
        except Exception as ex:  # keep the arXiv record, flag it
            f["date"] = year
            f["addendum"] = "[journal details UNVERIFIED: Crossref lookup failed]"
        f["doi"] = doi
        etype = "article"
    else:
        f["date"] = year
        etype = "online"
    f["annotation"] = f"Verified {TODAY}: " + " ; ".join(checked)
    body = ",\n".join(f"  {k} = {{{v}}}" if k != "title" else f"  {k} = {v}" for k, v in f.items())
    return f"@{etype}{{{key},\n{body}}}\n"


def from_doi(key, doi):
    curl, m = crossref(doi)
    authors = [name_bib(f"{a.get('given', '')} {a.get('family', '')}".strip()) for a in m.get("author", [])]
    f = {"author": " and ".join(authors), "title": "{" + tex((m.get("title") or [""])[0]) + "}",
         "journaltitle": tex((m.get("container-title") or [""])[0]),
         "date": str(m["issued"]["date-parts"][0][0]), "doi": doi}
    if m.get("volume"):
        f["volume"] = m["volume"]
    pg = m.get("page") or m.get("article-number")
    if pg:
        f["pages"] = pg.replace("-", "--")
    f["annotation"] = f"Verified {TODAY}: {curl}"
    etype = "book" if m.get("type") == "book" else "article"
    body = ",\n".join(f"  {k} = {{{v}}}" if k != "title" else f"  {k} = {v}" for k, v in f.items())
    return f"@{etype}{{{key},\n{body}}}\n"


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        key, ident = arg.split("=", 1)
        print(from_doi(key, ident[4:]) if ident.startswith("doi:") else from_arxiv(key, ident))
        time.sleep(5)
