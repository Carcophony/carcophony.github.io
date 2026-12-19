"""Makes the outside testers' copy of the dealer game in /by-appointment/, complete with its own pictures and font,
so nothing done in /test/dealer-work/ (the working copy) can change it, and it can be shut without touching anything else.
  python3 testers.py 3            copy test/dealer-work across as "Test 3"
  python3 testers.py close        shut it (the page says it's closed)
Only run it when EB says the testers should get a new version."""
import sys,os,re,shutil
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..'));S=R+'/test/dealer-work/';O=R+'/by-appointment/';what=sys.argv[1]
HEAD='<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow">'
shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
if what=='close':
    open(O+'index.html','w').write(HEAD+'<title>Closed</title><style>body{margin:0;min-height:100vh;display:grid;place-content:center;padding:24px;background:#0F63DC;color:#fff;font:700 24px/1.4 Arial,sans-serif;text-align:center}h1{font-size:44px;line-height:1.1;margin:0 0 12px}</style></head><body><h1>The garage is shut</h1><p>Thanks for having a go.</p></body></html>');sys.exit('closed')
def one(t,a,b):
    assert t.count(a)>=1,a;return t.replace(a,b)
os.makedirs(O+'cars')
for f in('engine','words','more','lore','faults','stories','fresh','new27','stories2'):shutil.copy(S+f+'.js',O)
c=open(S+'cars.js').read();n=0
for k,d in re.findall(r'(?:^|CARS=\{)"?(\w+)"?:\{.*?"d":"([^"]+)"',c,re.M):shutil.copy(R+d+k+'.webp',O+'cars/');n+=1
assert n==c.count('"d":'),(n,c.count('"d":'))
open(O+'cars.js','w').write(re.sub(r'"d":"[^"]+"','"d":"cars/"',c))
t=open(S+'index.html').read()
t=one(t,'/reference/cards/fonts/archivo.woff2','archivo.woff2');shutil.copy(R+'/reference/cards/fonts/archivo.woff2',O)
t=one(t,' (test)</title>','</title>')
t,m=re.subn(r'(<span class="rev">)[^<]*',r'\g<1>Test '+what,t);assert m==1
t,m=re.subn(r"'(?:work|ref2|next|bbfs)(Heard|Pack|Said)'",r"'appt\1'",t);assert m>=8,m
t=one(t,"['apptHeard','apptHeard','apptHeard','apptHeard','apptHeard']","['apptHeard']")
for f in('cars','words','more','lore','faults','stories','fresh','new27','stories2','engine'):t=one(t,f'"{f}.js"',f'"{f}.js?t={what}"')
open(O+'index.html','w').write(t)
bad=[x for f in os.listdir(O) if f.endswith(('.js','.html')) for x in re.findall(r'/(?:reference|test|notes)/[\w/-]*',open(O+f).read())];assert not bad,bad
print('Test',what,n,'cars')
