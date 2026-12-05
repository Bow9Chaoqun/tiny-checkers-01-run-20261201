import json,os,urllib.request as U
def P(p,b):return json.load(U.urlopen(U.Request(os.getenv("MAKEFUN_ENV_URL")+p,data=json.dumps(b).encode())))
B=int.bit_count;D=[(-1,1),(1,1),(1,-1),(-1,-1)];ST=[[-1]*4 for _ in range(64)];JM=[[(-1,0)]*4 for _ in range(64)];AL=0;CMK=2**64-1;CM=0x281428140000;INF=10**9;RM=[0]*8;AV=(0,3,7,12,18,25,34,0)
for s in range(64):
 f,r=s&7,s>>3
 if f+r&1:continue
 AL|=1<<s;RM[r]|=1<<s
 for i,(x,y)in enumerate(D):
  o=8*y+x
  if 0<=f+x<8 and 0<=r+y<8:ST[s][i]=s+o
  if 0<=f+2*x<8 and 0<=r+2*y<8:JM[s][i]=(s+o,s+2*o)
def V(a,b,c,d,n):
 ma,mb,mc,md=map(B,(a,b,c,d));T=ma+mb+mc+md;s=50*(2*(ma-mc)+3*(mb-md))*(40-T)//16
 for r in range(8):s+=AV[r]*(B(a&RM[r])-B(c&RM[7-r]))
 s+=3*(B(b&CM)-B(d&CM))
 return s
def G(a,b,c,d,t,co=0):
 M,K,O,ds,cr,ok=(a,b,c|d,(0,1),7,d)if not t else(c,d,a|b,(2,3),0,b)
 occ=a|b|c|d;R=[];Q=[];X=M|K
 while X:
  x=X&-X;q=x.bit_length()-1;X^=x;kg=K&x;dset=range(4)if kg else ds;st=[(q,occ^x,0,(q+1)<<88,1)]
  while st:
   cu,o2,cp,pa,pl=st.pop();ex=0
   for e in dset:
    mi,la=JM[cu][e]
    if mi+1:
     mb=1<<mi
     if O&mb and not cp&mb and not o2>>la&1:
      ex=1;ncp=cp|mb;np=pa|((la+1)<<(88+7*pl))
      if not kg and la>>3==cr:R.append(q|(la<<6)|(ncp<<12)|(50*(2*B(ncp)+B(ncp&ok))<<76)|(1<<87)|np)
      else:st.append((la,o2^mb,ncp,np,pl+1))
   if not ex and cp:R.append(q|(cu<<6)|(cp<<12)|(50*(2*B(cp)+B(cp&ok))<<76)|pa)
  if not co:
   for e in dset:
    z=ST[q][e]
    if z+1 and not occ>>z&1:Q.append(q|(z<<6)|((not kg and z>>3==cr)<<87)|(((q+1)<<88)|((z+1)<<95)))
 return R or Q
def A(a,b,c,d,t,m):
 q=m&63;cp=m>>12&CMK;qb=1<<q;zb=1<<(m>>6&63)
 if t:a,b,c,d=c,d,a,b
 if a&qb:
  a^=qb
  if m>>87&1:b|=zb
  else:a|=zb
 else:b^=qb;b|=zb
 c&=~cp;d&=~cp;return(c,d,a,b)if t else(a,b,c,d)
TT={};N=TN=0;KL=[0]*128
def S(a,b,c,d,t,n,e,al,be,y):
 global N;N+=1
 if N&511==0 and N>BD:raise Exception
 if n>=40:return 0
 ky=(a,b,c,d,t);ee=TT.get(ky);tm=ee[3]if ee else 0
 if e<=0:
  ms=G(a,b,c,d,t,1)
  if not ms:
   if not G(a,b,c,d,t):return-99999+y
   return V(a,b,c,d,n)if not t else-V(a,b,c,d,n)
  ms.sort(key=lambda m:-((1<<24)if m==tm else(m>>76&2047)+(m>>68&524288)));bs=-INF
  for m in ms:
   sc=-S(*A(a,b,c,d,t,m),1-t,0,e-1,-be,-al,y+1)
   if sc>bs:bs=sc
   if sc>al:al=sc
   if al>=be:break
  return bs
 if ee and y and ee[0]>=e and(ee[1]==0 or ee[2]>=be and ee[1]==1 or ee[2]<=al and ee[1]==2):return ee[2]
 ms=G(a,b,c,d,t)
 if not ms:return-99999+y
 ms.sort(key=lambda m:-((1<<24)if m==tm else(1<<20)+(m>>76&2047)+(m>>68&524288)if m>>12&CMK else(m>>68&524288)or((1<<18)if m==KL[y]else 0)));bs=-INF;bv=0;a0=al
 for i,m in enumerate(ms):
  cp=m>>12&CMK;nb=A(a,b,c,d,t,m);nn=0 if cp else n+1
  if i==0:sc=-S(*nb,1-t,nn,e-1,-be,-al,y+1)
  else:
   r=(i>5)+1 if(e>2 and i>1 and not cp and not m>>87&1 and m!=KL[y])else 0
   sc=-S(*nb,1-t,nn,e-1-r,-al-1,-al,y+1)
   if sc>al and(r or sc<be):sc=-S(*nb,1-t,nn,e-1,-be,-al,y+1)
  if sc>bs:bs=sc;bv=m
  if sc>al:al=sc
  if al>=be:KL[y]=m;break
 TT[ky]=(e,(bs>=be)+(bs<=a0)*2,bs,bv);return bs
def MS(m):
 s="";p=m>>88
 while p:v=(p&127)-1;s+="abcdefgh"[v&7]+str(1+v//8);p>>=7
 return s
def C(pos,legal):
 pt=pos.split();t=pt[1]=="w";n=int(pt[2]);B4=[0]*4
 for i,ch in enumerate(pt[0]):
  if ch!=".":B4["bBwW".index(ch)]|=1<<(2*i+(i//4&1))
 a,b,c,d=B4;ms=[m for m in G(a,b,c,d,t)if MS(m)in legal]
 if len(ms)<2:return legal[0]
 global BD,N,TN
 if len(TT)>15e5:TT.clear()
 T=B(a|b|c|d);BD=8000+6000*sum(map(T.__lt__,range(20,4,-3)))
 BD>>=TN>6.5e6
 N=0;best=ms[0]
 try:
  for e in range(1,64):
   al=-INF;bs=-INF;bv=best;ms.sort(key=lambda m:m!=best)
   for i,m in enumerate(ms):
    nb=A(a,b,c,d,t,m);nn=0 if m>>12&CMK else n+1
    s=-S(*nb,1-t,nn,e-1,-INF,-al,1)if i==0 else-S(*nb,1-t,nn,e-1,-al-1,-al,1)
    if i and s>al:s=-S(*nb,1-t,nn,e-1,-INF,-al,1)
    if s>bs:bs=s;bv=m
    if s>al:al=s
   best=bv
   if N>BD:break
 except Exception:pass
 TN+=N;return MS(best)
if __name__=="__main__":
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]!="over":
   L=g["legal_moves"];m=C(g["position"],L);g=P("/move",{"game":g["game"],"move":m})
