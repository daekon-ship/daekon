import cv2,numpy as np
R='/home/claude/daekon/public/latvanytervek/bognar-istvan/img/'
def fok(i,f):
    h,w=i.shape[:2];return cv2.warpAffine(i,cv2.getRotationMatrix2D((w/2,h/2),f,1),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def szin(i):   # egységes, visszafogott színvilág
    l=cv2.cvtColor(i,cv2.COLOR_BGR2LAB).astype(np.float32);l[:,:,1:]=128+(l[:,:,1:]-128)*.9;l[:,:,2]+=1
    L=l[:,:,0]/255;l[:,:,0]=255*(L+.10*(L-.45)*4*L*(1-L))
    return cv2.cvtColor(np.clip(l,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
V={'eloszto-bekotes':(2.2,130,65,1010,900),'oszlop':(0,120,20,1000,1130),'plomba':(0,230,180,1060,1120),'szauna':(0,150,0,978,900),
'muszer':(0,160,0,1240,1241),'merohely':(0,150,20,1088,880),'foldkabel':(-1.8,225,28,890,1280),
'szekreny-elotte':(0,0,36,1180,885),'szekreny-utana':(0,0,36,1180,885),'tarsashaz-elotte':(0,20,0,1120,840),'tarsashaz-utana':(0,0,75,1120,840)}
T=[]
for n,(f,x,y,w,h) in V.items():
    U='-v3-hd' if n in('eloszto-bekotes','foldkabel') else '-v2-hd'
    i=cv2.imread('/home/claude/work/hd-regi/'+n+'-hd.webp');i=fok(i,f) if f else i
    i=szin(i[y:y+h,x:x+w]);print(n,i.shape)
    cv2.imwrite(R+n+U+'.webp',i,[1*cv2.IMWRITE_WEBP_QUALITY,84])
    m=cv2.resize(i,(760,round(i.shape[0]*760/i.shape[1])),interpolation=cv2.INTER_AREA);cv2.imwrite(R+n+U+'-m.webp',m,[cv2.IMWRITE_WEBP_QUALITY,82])
    s=min(490/i.shape[1],440/i.shape[0]);j=cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);c=np.zeros((450,500,3),np.uint8);c[:j.shape[0],:j.shape[1]]=j;T.append(c)
T.append(T[0]*0);cv2.imwrite('vag.png',np.vstack([np.hstack(T[k:k+4]) for k in(0,4,8)]))
