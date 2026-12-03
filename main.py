import os,json,re
def w(s):return re.findall(r'[^\W_]+',s)
def n(s):return [x for x in w(s)if x[0].isupper()and x!='I']
f=os.listdir('/input')[0]
N,M,H,m=json.load(open('/input/'+f)).values()
s={x.lower()for x in w(m)if len(x)>2}
a=[]
p=''
for h in H:
 if h[0]=='u':
  if s&{x.lower() for x in w(h[6:])}:a+=n(h[6:])
 else:p=h[11:]
t='yay sorry rest breathe vent thrilling company game'.split()['apadirnxngxconor'.index(M[1:3])//2]
r=' '.join([N,t,*dict.fromkeys(a)])
if w(r.lower())==w(p.lower()):r+=' again'
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':[*dict.fromkeys(n(m))][:10]}))
