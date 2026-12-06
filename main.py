import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
L=lambda s:[w.lower()for w in W(s)]
M=dict(zip('hap sad tir anx ang exc lon bor'.split(),'yay hug nap safe vent hype alone game'.split()))
G=os.getenv
I=G('MAKEFUN_INPUT_DIR','/input');O=G('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=1)
for f in os.listdir(I):
 if f.endswith('.in'):
  c=json.load(open(I+'/'+f,encoding='utf8'))
  m=c['message'];H=c['history']
  g={w.lower()for w in W(m)if len(w)>2}
  b=[h[6:]for h in H if h[0]=='u'and any(len(w)>2 and w.lower()in g for w in W(h[6:]))]
  r=c['name']+', '+M[c['mood'][:3]]
  v=set(W(r))
  r+=' '+' '.join(dict.fromkeys(x for l in b for x in N(l)if x not in v))
  p=[h[11:]for h in H if h[0]!='u']
  if p and L(r)==L(p[-1]):r+=' ok'
  s=' '.join(dict.fromkeys(N(m)));e=[]
  while len(s)>100:
   i=s.rfind(' ',0,101)
   if i<0:break
   e.append(s[:i]);s=s[i+1:]
  if s:e.append(s)
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':e[:10]})+'\n')
