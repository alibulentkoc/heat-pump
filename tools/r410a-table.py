from CoolProp.CoolProp import PropsSI as P
import json
R='R410A'; eta=.68
r=lambda x,n=1:round(x,n)
T=list(range(-40,71,5))
off=P('H','T',273.15,'Q',0,R)-200e3
H=lambda *a:(P('H',*a,R)-off)/1e3
sat=[[t,r(P('P','T',t+273.15,'Q',0,R)/1e3),r(H('T',t+273.15,'Q',0)),r(H('T',t+273.15,'Q',1))] for t in T]
Te=list(range(-35,16,5));Tc=list(range(10,66,5))
h1=[];d1=[];h2=[];t2=[]
for e in Te:
  p=P('P','T',e+273.15,'Q',1,R)
  a=H('P',p,'T',e+278.15);s=P('S','P',p,'T',e+278.15,R)
  h1.append(r(a));d1.append(r(P('D','P',p,'T',e+278.15,R),2));A=[];B=[]
  for c in Tc:
    q=P('P','T',c+273.15,'Q',1,R)
    if q<=p: A.append(r(a));B.append(e+5);continue
    b=a+(H('P',q,'S',s)-a)/eta
    A.append(r(b));B.append(r(P('T','P',q,'H',b*1e3+off,R)-273.15))
  h2.append(A);t2.append(B)
print(json.dumps(dict(sat=sat,Te=Te,Tc=Tc,h1=h1,d1=d1,h2=h2,t2=t2),separators=(',',':')))
