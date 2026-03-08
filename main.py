U='Unknown'
T='script'
S=print
G='_'
H='Scripts' # 폴더 이름
import requests as V
from concurrent.futures import ThreadPoolExecutor as W
import os as A,time as I,threading as X
A.makedirs(H,exist_ok=True)
J=V.Session()
K=set()
L=X.Lock()
B=0
C={}
def Y(t):
	if not t:t=T
	t=t.strip().replace(' ',G)
	if len(t)>140:t=t[:140]
	return t
def Z(g,b):
	A=g+G+b
	with L:
		if A in C:C[A]+=1
		else:C[A]=1
		B=C[A]
	if B>1:return b+G+str(B)
	return b
def a(i,g,t,c):
	global B
	with L:
		if i in K:return
		K.add(i);B+=1;S(B,g,t)
	C=A.path.join(H,g)
	if not A.path.exists(C):A.makedirs(C)
	E=Y(t);F=Z(g,E)+'.lua';G=A.path.join(C,F)
	try:D=open(G,'w',encoding='utf-8');D.write(c);D.close()
	except:pass
def b(i,g,t):
	B='https://scriptblox.com/api/script/raw/'+str(i)
	try:
		A=J.get(B,timeout=6)
		if A.status_code==200:a(i,g,t,A.text)
	except:pass
D=1
M=67676
while D<=M:
	try:
		c=f"https://scriptblox.com/api/script/fetch?page={D}&max=20";N=J.get(c,timeout=10)
		if N.status_code!=200:break
		d=N.json();O=d.get('result',{});P=O.get('scripts',[])
		if not P:break
		Q=O.get('totalPages')
		if Q:M=Q
		# 더 빨리 하고싶음 max_workers 숫자 올리셈 (예: 44444)
		with W(max_workers=35)as e:
			R=[]
			for E in P:
				f=E.get('_id');g=E.get('title',T);h=E.get('game',{});F=h.get('name',U)
				if not F:F=U
				R.append(e.submit(b,f,F,g))
			for i in R:
				try:i.result()
				except:pass
		D+=1;I.sleep(.2)
	except:D+=1;I.sleep(2)
S('done',B)
