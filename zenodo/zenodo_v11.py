"""New Zenodo version of an existing record (same concept), in two steps. Token from ~/.config/zenodo/token, never printed.
  draft   <record_id> <state.json>                         -> creates the new-version draft, records its id and reserved DOI
  publish <state.json> <zip> <meta_patch.json>              -> replaces files, applies metadata patch, publishes
meta_patch.json: {"title":..., "version":..., "description_prefix":..., "description_replace": [[old,new],...]}"""
import json, sys, datetime
from pathlib import Path
import requests
B = "https://zenodo.org/api"
S = requests.Session(); S.headers["Authorization"] = "Bearer " + (Path.home() / ".config/zenodo/token").read_text().strip()
def ok(r):
    if not r.ok: print(r.status_code, r.text[:1000]); sys.exit(1)
    return r.json() if r.text else {}
cmd = sys.argv[1]
if cmd == "draft":
    rid, st = sys.argv[2], Path(sys.argv[3])
    latest = requests.get(f"{B}/records/{rid}/versions/latest").json()["id"]
    nv = ok(S.post(f"{B}/deposit/depositions/{latest}/actions/newversion"))
    d = ok(S.get(nv["links"]["latest_draft"]))
    doi = (d["metadata"].get("prereserve_doi") or {}).get("doi")
    st.write_text(json.dumps({"previous": latest, "draft_id": d["id"], "bucket": d["links"]["bucket"], "doi": doi}, indent=2))
    print(json.dumps({"previous": latest, "draft_id": d["id"], "doi": doi}))
elif cmd == "publish":
    st = json.loads(Path(sys.argv[2]).read_text()); z = Path(sys.argv[3]); patch = json.loads(Path(sys.argv[4]).read_text())
    did = st["draft_id"]
    d = ok(S.get(f"{B}/deposit/depositions/{did}"))
    for f in d.get("files", []):
        ok(S.delete(f["links"]["self"]))
    with z.open("rb") as fh:
        ok(S.put(f"{d['links']['bucket']}/{z.name}", data=fh))
    meta = d["metadata"]; meta.pop("doi", None)
    meta["publication_date"] = datetime.date.today().isoformat()
    for k in ("title", "version"):
        if k in patch: meta[k] = patch[k]
    desc = meta["description"]
    for old, new in patch.get("description_replace", []):
        assert old in desc, old[:80]; desc = desc.replace(old, new)
    meta["description"] = patch.get("description_prefix", "") + desc
    assert [c["name"] for c in meta["creators"]] == ["Pinho, Ricardo"], meta["creators"]
    assert meta["license"] in ("cc-by-4.0", {"id": "cc-by-4.0"}), meta["license"]
    ok(S.put(f"{B}/deposit/depositions/{did}", json={"metadata": meta}))
    p = ok(S.post(f"{B}/deposit/depositions/{did}/actions/publish"))
    res = dict(previous=st["previous"], id=p["id"], doi=p.get("doi"), conceptdoi=p.get("conceptdoi"), version=p["metadata"].get("version"))
    print(json.dumps(res))
