import cv2,numpy as np,sys,glob
o=sys.argv[1]
for f in sorted(glob.glob(o+'/*_relleno.png'),key=lambda s:int(s.split('/')[-1].split('_')[0])):
    a=cv2.imread(f).astype(int);t=cv2.imread(f.replace('relleno','tinta'));ink=(t.sum(2)<640).astype('u1')
    k=cv2.dilate(a.astype('u1'),np.ones((3,3)))-cv2.erode(a.astype('u1'),np.ones((3,3)));e=(k.max(2)>26).astype('u1')
    e[:6]=e[-6:]=0;e[:,:6]=e[:,-6:]=0
    fu=e&(1-cv2.dilate(ink,np.ones((5,5),'u1')));n,l,s,_=cv2.connectedComponentsWithStats(fu,connectivity=8);g=[i for i in range(1,n) if s[i,4]>60]
    m=np.isin(l,g);v=(a*.45+140).astype('u1');v[cv2.dilate(m.astype('u1'),np.ones((5,5)))>0]=(0,0,255);v[ink>0]=(0,0,0);cv2.imwrite(f.replace('relleno','fugas'),v)
    print(f.split('/')[-1].split('_')[0],f'borde sin tinta: {100*m.sum()/max(1,e.sum()):.1f}%',[tuple(int(q) for q in s[i,:4]) for i in g][:9])
