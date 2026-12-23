import cv2,glob,numpy as np,os
S=glob.glob('/tmp/claude-tool-results/*/')[0];R='/home/claude/daekon/public/latvanytervek/bognar-istvan/img/'
f=lambda k:cv2.imread(glob.glob(S+f'*in-chrome-blob*{k}*')[0])
def ossze(a,b):
    i=np.vstack([f(a)[:750],f(b)[:750]]);g=(i[:,:,1]>240)&(i[:,:,0]<25)&(i[:,:,2]<25);r=np.where(g.mean(1)>.9)[0]
    return i[:r[0]-2] if len(r) else i
def szep(i):
    i=cv2.fastNlMeansDenoisingColored(i,None,2,3,5,15).astype(np.float32)
    w=np.percentile(i.reshape(-1,3),96,axis=0);i*=1+.4*(w.max()/w-1)          # enyhe fehéregyensúly
    lo,hi=np.percentile(i,.4),np.percentile(i,99.6);i=.35*i+.65*(i-lo)*250/(hi-lo)
    i=np.clip(i,0,255).astype(np.uint8);l=cv2.cvtColor(i,cv2.COLOR_BGR2LAB)
    l[:,:,0]=cv2.addWeighted(l[:,:,0],.6,cv2.createCLAHE(1.6,(6,6)).apply(l[:,:,0]),.4,0);i=cv2.cvtColor(l,cv2.COLOR_LAB2BGR)
    return cv2.addWeighted(i,1.45,cv2.GaussianBlur(i,(0,0),1.4),-.45,0)
def takar(i,x0,y0,x1,y1):i[y0:y1,x0:x1]=cv2.GaussianBlur(i[y0:y1,x0:x1],(0,0),11)
def ment(i,n):
    for w,v in((1400,''),(760,'-m')):
        j=i if i.shape[1]<=w else cv2.resize(i,(w,round(i.shape[0]*w/i.shape[1])),interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'{R}{n}-hd{v}.webp',j,[cv2.IMWRITE_WEBP_QUALITY,80])
ment(szep(ossze('hio8r1','vc0e8s'))[:1390],'muszer')
ment(szep(ossze('iudir4','pbv90j')),'eloszto-bekotes')
ment(szep(ossze('xtqyc0','yh9cj7'))[:1176],'tarsashaz-utana')
ment(szep(ossze('3pyuap','vs9ubh'))[60:1236],'tarsashaz-elotte')
ment(szep(ossze('drpf1v','reiaj5')),'oszlop')
i=ossze('7ef7ut','tc0tft');takar(i,635,445,800,610);takar(i,590,680,680,748);ment(szep(i)[:,:1400],'plomba')
ment(szep(ossze('c72j3r','abrp4v'))[:900,440:],'szauna')
i=ossze('fh9q0q','rc9o0a');takar(i,975,525,1050,566);takar(i,1300,378,1420,448);takar(i,985,455,1058,490);ment(szep(i)[:1000,330:],'merohely')
ment(szep(ossze('m1lhky','86b1sl')),'foldkabel')
ment(szep(ossze('jqjvnv','j5w8ed')),'muhely')
a,b=ossze('w26xms','jhye1d'),ossze('awjf60','ngrkop')
m=np.zeros(a.shape[:2],np.uint8);r=a[490:590,822:1176];m[490:590,822:1176]=(r.min(2)>178)*255
a=cv2.inpaint(a,cv2.dilate(m,np.ones((13,13),np.uint8)),6,cv2.INPAINT_TELEA)
pa=np.float32([[1161,340],[821,747],[1190,742],[1322,399],[1338,787],[216,822],[1334,594]]);pb=np.float32([[1209,300],[844,742],[1246,735],[1382,364],[1398,779],[212,811],[1391,572]])
H,_=cv2.findHomography(pb,pa,cv2.RANSAC,9)
s=cv2.SIFT_create(6000);G=lambda x:cv2.createCLAHE(3,(8,8)).apply(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY))
w=cv2.warpPerspective(b,H,(a.shape[1],a.shape[0]));k1,d1=s.detectAndCompute(G(a),None);k2,d2=s.detectAndCompute(G(w),None)
M=[(k1[p.queryIdx].pt,k2[p.trainIdx].pt) for p,q in cv2.BFMatcher().knnMatch(d1,d2,k=2) if p.distance<.8*q.distance]
M=[(p,q) for p,q in M if np.hypot(p[0]-q[0],p[1]-q[1])<22];print('parok',len(M))
if len(M)>25:
    H2,_=cv2.findHomography(np.float32([q for p,q in M]),np.float32([p for p,q in M]),cv2.RANSAC,4);w=cv2.warpPerspective(b,H2@H,(a.shape[1],a.shape[0]))
v=cv2.warpPerspective(np.full(b.shape[:2],255,np.uint8),H,(a.shape[1],a.shape[0]));print('fekete szel',[int(x) for x in((v[600]>0).argmax(),(v[600,::-1]>0).argmax(),(v[:,700]>0).argmax(),(v[::-1,700]>0).argmax())])
x0,y0,W,Hh=100,70,1376,1032
ment(szep(a)[y0:y0+Hh,x0:x0+W],'szekreny-elotte');ment(szep(w)[y0:y0+Hh,x0:x0+W],'szekreny-utana')
N=['muszer','eloszto-bekotes','oszlop','plomba','szauna','merohely','foldkabel','muhely','tarsashaz-elotte','tarsashaz-utana','szekreny-elotte','szekreny-utana']
o=np.zeros((3*450,4*560,3),np.uint8)
for n,q in enumerate(N):
    j=cv2.imread(R+q+'-hd.webp');s_=min(550/j.shape[1],440/j.shape[0]);j=cv2.resize(j,None,fx=s_,fy=s_,interpolation=cv2.INTER_AREA);o[n//4*450:n//4*450+j.shape[0],n%4*560:n%4*560+j.shape[1]]=j
cv2.imwrite('hd.png',o)
