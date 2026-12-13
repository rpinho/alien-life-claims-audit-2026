import requests, sys, re
def raw(o,r,c,p):
    x=requests.get(f'https://raw.githubusercontent.com/{o}/{r}/{c}/{p}',timeout=60); return x.status_code,x.text
loc=open(sys.argv[1]).read()
s,t=raw('rpinho','technosignature-claims-scorecard-2026',open(sys.argv[2]).read().strip(),'claims/source_notes.md'); print('source_notes',s,t==loc)
sk='ad10a762f53cb14bb93206249a18d0477af29671'
base='findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/'
for p in ['findings/tyc-5808-328-1-gaia-dr4-865nm-transient.md']+[base+f for f in ['independent-check-significance.md','pair-selection-audit.md','detector-scatter-and-population-controls.md','dr3-uncertainty-and-dr4-controls.md','siraji-independent-verification.md','865nm-spikes-match-documented-rvs-artefacts.md']]:
    s,t=raw('macrogrants','skydex',sk,p); print(p,s,len(t))
    open('/tmp/sk_'+p.split('/')[-1],'w').write(t)
for c in ['baab0047c0cd943de7fc061ccd7605c91a110f53','e7979cab7d6e7055d04fdad2d736f58349cc0229']:
    for p in ['README.md','paper/manuscript.md','ELG-4_GaiaDR4_1227155036451758208/README.md']:
        s,t=raw('pharaouk','elg-discoveries',c,p); print(c[:7],p,s,len(t)); open(f'/tmp/elg_{c[:7]}_'+p.replace('/','_'),'w').write(t)
