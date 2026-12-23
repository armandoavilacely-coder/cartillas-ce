import sys,glob,os,io; sys.path.insert(0,'/home/claude/logo'); import lk,cv2,numpy as np
from playwright.sync_api import sync_playwright as S
os.makedirs('ogn',exist_ok=True); done=[];no=[]
with S() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1200,'height':400})
    g.set_content('<body style="margin:0;background:transparent;line-height:0">'+lk.lockup(300,1)); LG=cv2.imdecode(np.frombuffer(g.locator('svg').screenshot(omit_background=True),np.uint8),-1)
    g.set_content('<body style="margin:0;background:transparent;line-height:0"><div id=a style="width:600px;height:570px;display:grid;place-items:center">'+lk.solo(540)+'</div>'); g.set_viewport_size({'width':700,'height':700}); open('ogn/og-logo-firma.png','wb').write(g.locator('#a').screenshot(omit_background=True))
    g.set_content('<body style="margin:0;background:transparent;line-height:0"><div id=a style="width:600px;height:600px;border-radius:84px;background:#EAF3FF;display:grid;place-items:center">'+lk.solo(360)+'</div>'); open('ogn/og-firma-cuadro.png','wb').write(g.locator('#a').screenshot(omit_background=True))
    b.close()
for f in sorted(glob.glob('ogs/*.png')):
    n=os.path.basename(f); a=cv2.imread(f); H,W=a.shape[:2]
    if n in('og-logo-firma.png','og-firma-cuadro.png','poster.png'): continue
    if not((W,H)==(1200,630) or 'portada' in n): continue
    # placa blanca del logo arriba a la izquierda
    w=(a.min(2)>235).astype(np.uint8); w[int(H*.24):]=0; w[:,int(W*.24):]=0
    k,_,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(w,cv2.MORPH_CLOSE,np.ones((9,9)))); c=[s for s in st[1:] if .85<s[2]/s[3]<1.18 and s[2]>=W*.035]
    if not c: no.append(n); continue
    x,y,q,_,_=max(c,key=lambda s:s[4]); x1=int(x+q*4.6); m=np.zeros((H,W),np.uint8); roi=(slice(max(0,y-8),y+q+10),slice(max(0,x-8),x1))
    r=a[roi].astype(int); bg=np.median(r[:,-12:],axis=(0,1)); mm=(np.abs(r-bg).max(2)>26).astype(np.uint8)*255; mm=cv2.dilate(mm,np.ones((9,9))); m[roi]=mm; m[max(0,y-6):y+q+8,max(0,x-6):x+q+8]=255
    o=cv2.inpaint(a,m,5,cv2.INPAINT_TELEA); o[roi]=np.where(m[roi][...,None]>0,cv2.GaussianBlur(o,(0,0),9)[roi],o[roi])
    h=int(q*1.12); L=cv2.resize(LG,(int(h*LG.shape[1]/LG.shape[0]),h),interpolation=cv2.INTER_AREA); yy=y+q//2-h//2; al=L[...,3:]/255.; s=o[yy:yy+h,x:x+L.shape[1]]; o[yy:yy+h,x:x+L.shape[1]]=(s*(1-al)+L[...,:3]*al).round(); cv2.imwrite('ogn/'+n,o); done.append(n)
print(len(done),'no:',no)
W=np.full((((len(done)+5)//6)*200,6*330,3),120,np.uint8)
for i,n in enumerate(done):
    a=cv2.imread('ogn/'+n); s=min(320/a.shape[1],190/(a.shape[0]*.3 if 'portada' in n else a.shape[0])); a=a[:int(a.shape[0]*.3)] if 'portada' in n else a; a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); W[i//6*200:i//6*200+a.shape[0],i%6*330:i%6*330+a.shape[1]]=a
cv2.imwrite('/tmp/ogn.png',W)
