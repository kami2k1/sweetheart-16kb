import json,os,re
W=re.compile(r'[^\W_]+').findall
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
n,m,h,g=json.load(open(I+'/'+f)).values()
s={x.lower() for x in W(g) if x[2:]}
r=[]
for x in h:
 if x[0]=='u':
  t=x[6:]
  if any(y[2:] and y.lower() in s for y in W(t)):
   for y in W(t):
    if y!='I' and y[0].isupper() and y not in r:r.append(y)
p=n+', '+M[m]+'! '+' '.join(r+["I'm here, listening close."])
e=[]
for y in W(g):
 if y!='I' and y[0].isupper() and y not in e:e.append(y)
o=[' '.join(e)] if e else []
if o and len(o[0])>100:o=o[0].split()
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':o})+'\n')
