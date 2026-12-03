import json,os,re
W=re.compile(r'[^\W_]+').findall
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
n=d['name'];h=d['history'];m=d['message']
s={w.lower() for w in W(m) if w[2:]}
R=[]
for x in h:
 if x[:6]=='user: ':
  t=x[6:]
  if any(w[2:]and w.lower() in s for w in W(t)):R+=[w for w in W(t) if w[0].isupper()and w!='I']
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}[d['mood']]
r=f"{n}, {M}! I am here and I remember {' and '.join(R)}." if R else f"{n}, {M}! I am here for you."
c=[x[11:] for x in h if x[:11]=='companion: ']
if c and [w.lower() for w in W(r)]==[w.lower() for w in W(c[-1])]:r+=' again'
g=[w for w in W(m) if w[0].isupper()and w!='I']
os.makedirs('/output',exist_ok=True)
json.dump({'reply':r,'remember':[' '.join(g)] if g else []},open('/output/'+f[:-3]+'.out','w'))
