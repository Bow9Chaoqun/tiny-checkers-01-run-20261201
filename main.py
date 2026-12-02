import json,os,urllib.request as U
def P(p,b):return json.load(U.urlopen(U.Request(os.getenv("MAKEFUN_ENV_URL")+p,data=json.dumps(b).encode())))
D=[(-1,1,7),(1,1,9),(1,-1,-7),(-1,-1,-9)];ST={};JM={};AL=0;AV=[0,3,6,11,16,23,32,0]
for s in range(64):
 f,r=s&7,s>>3
 if(f+r)%2:continue
 AL|=1<<s;ST[s]=[s+o if 0<=f+x<8 and 0<=r+y<8 else s for x,y,o in D]
 JM[s]=[(s+o,s+2*o)if 0<=f+2*x<8 and 0<=r+2*y<8 else(s,s)for x,y,o in D]
def MB(M,K,g,E2):
 F=(E2>>7)|(E2>>9);B=(E2<<7)|(E2<<9);return(M&(F if g>0 else B)).bit_count()+(K&(F|B)).bit_count()
def V(a,b,c,d):
 u=a.bit_count();v=c.bit_count();i=b.bit_count();j=d.bit_count()
 s=(100*(u-v)+145*(i-j))*(42-u-v-i-j)//16
 for X,g,o in((a,1,c|d),(c,-1,a|b)):
  while X:
   x=X&-X;q=x.bit_length()-1;X^=x;r=q>>3 if g>0 else 7-(q>>3);s+=g*AV[r]
   if not(o>>8*(q>>3)+8 if g>0 else o&((1<<8*(q>>3))-1)):s+=g*AV[r]*2
 for X,g in((b,1),(d,-1)):
  while X:x=X&-X;q=x.bit_length()-1;X^=x;s+=g*2*(10-abs(2*(q&7)-7)-abs(2*(q>>3)-7))
 E2=AL^a^b^c^d;s+=3*(MB(a,b,1,E2)-MB(c,d,-1,E2))
 if not a|c:
  if i==j:s//=4
  else:
   s+=(i-j)*25;X=d if i>j else b;g=6*(i>j)-3
   while X:x=X&-X;q=x.bit_length()-1;X^=x;s+=g*max(abs(2*(q&7)-7),abs(2*(q>>3)-7))
 return s
def G(a,b,c,d,t):
 M,K,O,md,cr=(a,b,c|d,(0,1),7)if not t else(c,d,a|b,(2,3),0)
 oc=a|b|c|d;R=[];Q=[];X=M|K
 while X:
  x=X&-X;q=x.bit_length()-1;X^=x;ds=range(4)if K&x else md;st=[(q,oc^x,0,(q,))]
  while st:
   cu,o2,cp,pa=st.pop();ex=0
   for e in ds:
    mi,la=JM[cu][e];mb=1<<mi
    if O&mb and not cp&mb and not o2>>la&1:
     ex=1
     if not K&x and la>>3==cr:R.append((q,la,cp|mb,1,pa+(la,)))
     else:st.append((la,o2^mb,cp|mb,pa+(la,)))
   if not ex and cp:R.append((q,cu,cp,0,pa))
  for e in ds:
   z=ST[q][e]
   if not oc>>z&1:Q.append((q,z,0,not K&x and z>>3==cr,(q,z)))
 return R or Q
def A(a,b,c,d,t,m):
 q,z,cp,cr,_=m;qb=1<<q;zb=1<<z
 if t:a,b,c,d=c,d,a,b
 if a&qb:a^=qb;b|=zb*cr;a|=zb*(1-cr)
 else:b^=qb;b|=zb
 c&=~cp;d&=~cp
 return(c,d,a,b)if t else(a,b,c,d)
INF=10**9;TT={};N=0;BD=0;Stop=Exception;KL={}
def OV(m,tm,y,t,a,b,c,d):
 if tm and m[:3]==tm[:3]:return 10**6
 if m[2]:
  e=m[2];o1,o2=(c,d)if not t else(a,b);return 10**5+100*(e&o1).bit_count()+145*(e&o2).bit_count()+250*m[3]
 return 6e4 if m[3]else 5e4 if KL.get(y)==m[:3]else 0
def S(a,b,c,d,t,n,e,al,be,y):
 global N;N+=1
 if N>BD:raise Stop
 if n>=40:return 0
 ky=(a,b,c,d,t,n);tt=TT.get(ky)
 if tt and tt[0]>=e and y and(tt[2]==0 or tt[2]==1 and tt[1]>=be or tt[2]==2 and tt[1]<=al):return tt[1]
 ms=G(a,b,c,d,t)
 if not ms:return-99999+y
 if e<=0 and not ms[0][2]:
  s=V(a,b,c,d);return s if not t else-s
 ms.sort(key=lambda m:-OV(m,tt[3]if tt else None,y,t,a,b,c,d))
 bs=-INF;bv=None;a0=al;e2=e-(len(ms)>1)
 for i,m in enumerate(ms):
  nb=A(a,b,c,d,t,m);nn=(n+1)*(not m[2])
  if i==0:sc=-S(*nb,1-t,nn,e2,-be,-al,y+1)
  else:
   r=i>1 and not m[2] and not m[3] and e>=3
   sc=-S(*nb,1-t,nn,e2-r,-al-1,-al,y+1)
   if sc>al and(r or sc<be):sc=-S(*nb,1-t,nn,e2,-be,-al,y+1)
  if sc>bs:bs=sc;bv=m
  al=max(al,sc)
  if al>=be:
   if not m[2]:KL[y]=m[:3]
   break
 TT[ky]=(e,bs,1 if bs>=be else 2 if bs<=a0 else 0,bv)
 return bs
def MS(m):return"".join("abcdefgh"[s&7]+str((s>>3)+1)for s in m[4])
def C(pos,legal):
 pt=pos.split();t=pt[1]=="w";n=int(pt[2]);B=[0]*4
 for i,ch in enumerate(pt[0]):
  if ch!=".":B["bBwW".index(ch)]|=1<<(2*i+((i//4)&1))
 a,b,c,d=B;ms=[m for m in G(a,b,c,d,t)if MS(m)in legal]
 if not ms:return legal[0]
 if len(ms)==1:return MS(ms[0])
 global BD,N
 TT.clear()
 T=(a|b|c|d).bit_count();BD=[27,18,12,9,7,6][(T>5)+(T>8)+(T>11)+(T>15)+(T>19)]*1000//(1+(n>15)+(n>27))
 N=0;ky=(a,b,c,d,t,n);bs=None
 try:
  for e in range(1,35):
   S(a,b,c,d,t,n,e,-INF,INF,0);bs=TT[ky][3]
   if TT[ky][1]>9e4 or N>BD:break
 except Stop:pass
 if not bs or MS(bs)not in legal:bs=ms[0]
 return MS(bs)
if __name__=="__main__":
 while True:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]!="over":
   L=g["legal_moves"]
   try:mv=C(g["position"],L)
   except Exception:mv=L[0]
   try:g=P("/move",{"game":g["game"],"move":mv})
   except Exception:g=P("/move",{"game":g["game"],"move":L[0]})
