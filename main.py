import json,os,re
W=re.compile(r'[^\W_]+').findall
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
d=json.load(open(I+'/'+f))
n,m,h,g=d['name'],d['mood'],d['history'],d['message']
s={x.lower() for x in W(g) if len(x)>2}
r=[]
for x in h:
 if x[0]=='u':
  t=x[6:]
  if any(len(y)>2 and y.lower() in s for y in W(t)):
   for y in W(t):
    if y!='I' and y[0].isupper() and y not in r:r.append(y)
p=n+', '+M[m]+'! '+' '.join(r+["I'm here, listening close."])
e=[]
for y in W(g):
 if y!='I' and y[0].isupper() and y not in e:e.append(y)
o=[]
for y in e:
 if o and len(o[-1])+1+len(y)<101:o[-1]+=' '+y
 else:o.append(y)
os.makedirs(O,exist_ok=True)
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':o})+'\n')
