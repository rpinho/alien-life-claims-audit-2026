"""Zenodo deposit in two steps. `reserve` creates a draft with a pre-reserved DOI; `publish ZIP` uploads and publishes it.
The token is read from ~/.config/zenodo/token and never printed."""
import json, sys
from pathlib import Path
import requests

B = "https://zenodo.org/api"
REPO = "https://github.com/rpinho/alien-life-claims-audit-2026"
S = requests.Session()
S.headers["Authorization"] = "Bearer " + (Path.home() / ".config/zenodo/token").read_text().strip()
DRAFT = Path(__file__).with_name("draft.json")
RECEIPT = Path(__file__).with_name("receipt.json")

desc = """<p>An audit of every alien-life claim and candidate signal our open-science lanes checked in December 2026, with a survey of the detection methods. It covers 59 Breakthrough Listen radio signals of interest (37 scored), 24 infrared-excess objects framed around Dyson-style waste heat, and 6 claims that the interstellar object 3I/ATLAS may be artificial. It also summarises other people's public review of a Gaia DR4 865.68 nm line and our own DESI laser-line and ZTF dimming searches. A K2-18b biosignature re-analysis is listed as in progress.</p>
<p><b>None held up</b> as evidence of technology or life. This is not "all disproved": some items were explained, some not refuted but not evidence either, and some remain unexplained in the same way known natural objects are.</p>
<p>The audit adds no new analysis. Every number is taken from a released record (DOIs 10.5281/zenodo.25146855, 25147066, 25140778, 25151007, 25142129), with a source map and copies of the records at the commits read.</p>
<p>Ricardo Pinho directed the work; AI agents (Claude) did the analysis in each lane and wrote this audit; a separate blind AI referee checked it against the sources in two rounds. Not peer-reviewed.</p>"""

meta = dict(
    title="Are we alone? An audit of every alien-life claim and candidate signal we checked, December 2026",
    upload_type="publication", publication_type="report", description=desc, access_right="open",
    license="cc-by-4.0", creators=[dict(name="Pinho, Ricardo", orcid="0009-0006-2744-2599")],
    keywords=["SETI", "technosignatures", "Breakthrough Listen", "Dyson spheres", "infrared excess", "3I/ATLAS",
              "interstellar objects", "laser SETI", "DESI", "ZTF", "biosignatures", "audit", "open science"],
    related_identifiers=[dict(identifier=REPO, relation="isSupplementedBy", resource_type="software")]
    + [dict(identifier=f"10.5281/zenodo.{i}", relation="references", resource_type="publication-report")
       for i in (25146855, 25147066, 25140778, 25151007, 25142129)],
    version="1.0", language="eng", prereserve_doi=True)

if sys.argv[1] == "reserve":
    r = S.post(f"{B}/deposit/depositions", json={}); r.raise_for_status(); d = r.json()
    r = S.put(f"{B}/deposit/depositions/{d['id']}", json={"metadata": meta}); r.raise_for_status()
    doi = r.json()["metadata"]["prereserve_doi"]["doi"]
    DRAFT.write_text(json.dumps({"id": d["id"], "bucket": d["links"]["bucket"], "doi": doi}))
    print(d["id"], doi)
elif sys.argv[1] == "publish":
    dr = json.loads(DRAFT.read_text()); z = Path(sys.argv[2])
    with z.open("rb") as fh:
        S.put(f"{dr['bucket']}/{z.name}", data=fh).raise_for_status()
    p = S.post(f"{B}/deposit/depositions/{dr['id']}/actions/publish"); p.raise_for_status(); j = p.json()
    RECEIPT.write_text(json.dumps({"id": j["id"], "doi": j["doi"], "conceptdoi": j.get("conceptdoi")}))
    print(j["id"], j["doi"], j.get("conceptdoi"))
