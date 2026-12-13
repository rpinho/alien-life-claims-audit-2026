import os, sys, requests, json
root = sys.argv[1]
src = os.path.join(root, 'sources')
for repo in sorted(os.listdir(src)):
    d = os.path.join(src, repo)
    if not os.path.isdir(d): continue
    commit = open(os.path.join(d, 'COMMIT')).read().strip()
    for fn in sorted(os.listdir(d)):
        if fn == 'COMMIT': continue
        rp = 'claims/source_notes.md' if fn=='claims_source_notes.md' else fn
        r = requests.get(f'https://raw.githubusercontent.com/rpinho/{repo}/{commit}/{rp}', timeout=60)
        loc = open(os.path.join(d, fn), 'rb').read()
        print(repo, fn, r.status_code, 'MATCH' if r.status_code == 200 and r.content == loc else 'DIFF')
for z in [25140778, 25142129, 25146855, 25147066, 25151007]:
    r = requests.get(f'https://zenodo.org/api/records/{z}', timeout=60)
    j = r.json() if r.status_code == 200 else {}
    loc = json.load(open(os.path.join(src, f'zenodo_{z}.json')))
    print(z, r.status_code, j.get('doi'), j.get('metadata', {}).get('title', '')[:70], j.get('metadata', {}).get('version'), 'localDOI', loc.get('doi'), 'titles-equal', j.get('metadata', {}).get('title') == loc.get('metadata', {}).get('title'))
