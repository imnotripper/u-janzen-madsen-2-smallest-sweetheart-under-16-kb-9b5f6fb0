import json,os,re;I='/input/'
F=re.findall;P=r'\w+'
N=lambda s:[x for x in F(P,s)if x[0].isupper()and x!='I']
J=lambda s:' '.join(map(str.lower,F(P,s)))
M='happy sad tired anxious angry excited lonely bored'.split()
T='yay glad hug heart nap rest calm safe vent rant hype eager alone visit game quest'.split()
f=next(x for x in os.listdir(I)if'.in'in x)
n,m,h,g=json.load(open(I+f)).values()
G={x.lower()for x in F(P,g)if x[2:]}
B=[u[6:]for u in h if u[0]=='u'and any(x[2:]and x in G for x in F(P,u[6:].lower()))]
R=dict.fromkeys(x for u in B for x in N(u))
D=list(dict.fromkeys(N(g)))
L=next((x[11:]for x in h[::-1]if x[0]=='c'),'')
for w in T[M.index(m)*2:][:2]:
 r=f"{n}, {w}! i remember "+", ".join(R)+"."
 if J(r)!=J(L):break
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':D})+'\n')
