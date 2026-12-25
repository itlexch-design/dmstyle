import re,math
I={
'person':'M12 4a4 4 0 1 0 0 8a4 4 0 1 0 0-8M4 21c0-4.5 3.5-7 8-7s8 2.5 8 7',
'flask':'M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3M8 15h8',
'bomb':'M10 8a6 6 0 1 0 0 12a6 6 0 1 0 0-12M14 9l3-3M17 6l2-1M16 3l1 2',
'spike':'M3 18l3-9 3 6 3-10 3 10 3-6 3 9zM3 21h18',
'scroll':'M7 4h11v15a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-2h3zM7 4a2 2 0 0 0-2 2v11M10 9h5M10 13h5',
'target':'M12 6a6 6 0 1 0 0 12a6 6 0 1 0 0-12M12 2v5M12 17v5M2 12h5M17 12h5',
'shuriken':'M12 2l2.5 7.5L22 12l-7.5 2.5L12 22l-2.5-7.5L2 12l7.5-2.5zM12 10.2a1.8 1.8 0 1 0 0 3.6a1.8 1.8 0 1 0 0-3.6',
'chakra':'M12 12c0-2 3-2 3 0 0 3-5 3-5-1 0-4 7-4 7 1 0 5-9 6-9 0 0-3 2-6 5-6 4 0 6 4 5 7M4 15c1 3 4 5 8 5',
'swap':'M4 9h15l-4-4M20 15H5l4 4',
'shield':'M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6zM12 8v8M8 12h8',
'attack':'M7 12V6a1.5 1.5 0 0 1 3 0v5V4a1.5 1.5 0 0 1 3 0v7V5a1.5 1.5 0 0 1 3 0v8l1-2a1.5 1.5 0 0 1 2.5 1.5L17 18c-1 2-3 3-5 3-4 0-6-2-6-5v-3a1.5 1.5 0 0 1 1-1.4z',
'jump':'M6 12l6-6 6 6M6 19l6-6 6 6',
'prev':'M15 5l-8 7 8 7z','next':'M9 5l8 7-8 7z'}
FILL={'prev','next'}
def arc(x1,y1,rx,ry,phi,fa,fs,x2,y2):
    p=math.radians(phi);c,s=math.cos(p),math.sin(p)
    dx,dy=(x1-x2)/2,(y1-y2)/2;x1p=c*dx+s*dy;y1p=-s*dx+c*dy
    rx,ry=abs(rx),abs(ry);l=x1p**2/rx**2+y1p**2/ry**2
    if l>1: rx*=math.sqrt(l);ry*=math.sqrt(l)
    num=rx*rx*ry*ry-rx*rx*y1p**2-ry*ry*x1p**2;den=rx*rx*y1p**2+ry*ry*x1p**2
    co=math.sqrt(max(0,num/den))*(-1 if fa==fs else 1)
    cxp=co*rx*y1p/ry;cyp=-co*ry*x1p/rx
    cx=c*cxp-s*cyp+(x1+x2)/2;cy=s*cxp+c*cyp+(y1+y2)/2
    ang=lambda ux,uy,vx,vy:math.atan2(ux*vy-uy*vx,ux*vx+uy*vy)
    t1=ang(1,0,(x1p-cxp)/rx,(y1p-cyp)/ry);dt=ang((x1p-cxp)/rx,(y1p-cyp)/ry,(-x1p-cxp)/rx,(-y1p-cyp)/ry)
    if not fs and dt>0: dt-=2*math.pi
    if fs and dt<0: dt+=2*math.pi
    n=max(1,math.ceil(abs(dt)/(math.pi/2)));d=dt/n;k=4/3*math.tan(d/4);out=[]
    pt=lambda t:(cx+rx*math.cos(t)*c-ry*math.sin(t)*s, cy+rx*math.cos(t)*s+ry*math.sin(t)*c)
    dv=lambda t:(-rx*math.sin(t)*c-ry*math.cos(t)*s, -rx*math.sin(t)*s+ry*math.cos(t)*c)
    for i in range(n):
        a=t1+i*d;b=a+d;p0=pt(a);p3=pt(b);d0=dv(a);d3=dv(b)
        out.append(('C',p0[0]+k*d0[0],p0[1]+k*d0[1],p3[0]-k*d3[0],p3[1]-k*d3[1],p3[0],p3[1]))
    return out
def parse(d):
    tk=re.findall(r'[A-Za-z]|-?\d*\.?\d+',d);i=0;ops=[];x=y=sx=sy=0;cmd=None;lc=None
    def num():
        nonlocal i;v=float(tk[i]);i+=1;return v
    def flag():
        nonlocal i;t=tk[i]
        if len(t)>1 and t[0] in'01': tk[i]=t[1:];return int(t[0])
        i+=1;return int(float(t))
    guard=0
    while i<len(tk):
        guard+=1;assert guard<5000,('stuck',cmd,tk[i])
        if tk[i].isalpha(): cmd=tk[i];i+=1
        r=cmd.islower();C=cmd.upper();nlc=None
        if C=='Z': ops.append(('Z',));x,y=sx,sy;lc=None;continue
        if C=='M': a,b=num(),num();x,y=(x+a,y+b) if r else (a,b);sx,sy=x,y;ops.append(('M',x,y));cmd='l' if r else 'L'
        elif C=='L': a,b=num(),num();x,y=(x+a,y+b) if r else (a,b);ops.append(('L',x,y))
        elif C=='H': a=num();x=x+a if r else a;ops.append(('L',x,y))
        elif C=='V': a=num();y=y+a if r else a;ops.append(('L',x,y))
        elif C in 'CS':
            if C=='C': v=[num() for _ in range(6)]
            else:
                q=[num() for _ in range(4)]
                c1=(2*x-lc[0],2*y-lc[1]) if lc else (x,y)
                if r: q=[q[0]+x,q[1]+y,q[2]+x,q[3]+y]
                v=[c1[0],c1[1]]+q
                r=False
            if r: v=[v[0]+x,v[1]+y,v[2]+x,v[3]+y,v[4]+x,v[5]+y]
            ops.append(('C',*v));nlc=(v[2],v[3]);x,y=v[4],v[5]
        elif C=='A':
            rx,ry,ph=num(),num(),num();fa=flag();fs=flag();a,b=num(),num()
            if r:a+=x;b+=y
            ops+=arc(x,y,rx,ry,ph,fa,fs,a,b);x,y=a,b
        else: raise SystemExit('unsupported '+cmd)
        lc=nlc
    return ops
h=['// Generated: icon paths as absolute M/L/C/Z ops in a 24x24 box.','typedef struct { char op; float v[6]; } DmOp;','typedef struct { const char *name; int fill; int n; const DmOp *ops; } DmIcon;']
tab=[]
for k,d in I.items():
    ops=parse(d);rows=[]
    for o in ops:
        v=list(o[1:])+[0]*(6-len(o[1:]));rows.append("{'%s',{%s}}"%(o[0],','.join('%.3f'%t for t in v)))
    h.append(f'static const DmOp dm_ops_{k}[] = {{{",".join(rows)}}};')
    tab.append(f'{{"{k}",{1 if k in FILL else 0},{len(ops)},dm_ops_{k}}}')
h.append('static const DmIcon dm_icons[] = {'+','.join(tab)+'};')
h.append(f'#define DM_ICON_COUNT {len(tab)}')
open('DmIcons.h','w').write('\n'.join(h)+'\n')
print(len(tab),'icons')
