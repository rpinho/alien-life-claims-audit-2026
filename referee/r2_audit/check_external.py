import requests, sys
out=sys.argv[1]
def raw(o,r,c,p):
    x=requests.get(f'https://raw.githubusercontent.com/{o}/{r}/{c}/{p}',timeout=60); return x.status_code,x.text
sk='ad10a762f53cb14bb93206249a18d0477af29671'
base='findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/'
for p in ['findings/tyc-5808-328-1-gaia-dr4-865nm-transient.md']+[base+f for f in ['independent-check-significance.md','pair-selection-audit.md','detector-scatter-and-population-controls.md','dr3-uncertainty-and-dr4-controls.md','siraji-independent-verification.md','865nm-spikes-match-documented-rvs-artefacts.md']]:
    s,t=raw('macrogrants','skydex',sk,p); print(p,s,len(t)); open(out+'/sk_'+p.split('/')[-1],'w').write(t)
for c in ['baab0047c0cd943de7fc061ccd7605c91a110f53','e7979ca']:
    for p in ['README.md','paper/manuscript.md']:
        s,t=raw('pharaouk','elg-discoveries',c,p); print(c[:7],p,s,len(t)); open(f'{out}/elg_{c[:7]}_'+p.replace('/','_'),'w').write(t)
