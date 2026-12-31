"""Matplotlib plotting functions for the worked graphing examples."""
from graph_inputs import parameters, axis_names, wave, point, table_value

TEAL, RUST, GRAY = '#00756e', '#b3461a', '#617783'

def grid(start, stop, count=120):
    return [start+(stop-start)*r/count for r in range(count+1)]

def graph_new(ax, i, j):
    """Draw card i, worked example j, into a Matplotlib Axes."""
    z=parameters(i,j)
    xl,yl=axis_names(i,j)
    ax.set_xlabel(xl)
    ax.set_ylabel(yl)
    ax.grid(True, color='#dce5e8', linewidth=.55, alpha=.85)
    ax.set_axisbelow(True)
    def curve(xs,ys,color=TEAL,style='-'):
        ax.plot(xs,ys,style,color=color,lw=1.45,zorder=2)
    def dots(xs,ys,color=RUST,empty=False):
        ax.scatter(xs,ys,s=22,edgecolors=color,linewidths=1.1,
                   facecolors='white' if empty else color,zorder=5)
    def zero():
        ax.axhline(0,color=GRAY,lw=.75)
        ax.axvline(0,color=GRAY,lw=.75)
    if i==43:
        x,y,s,t=z
        zero()
        ax.set_xticks([a*s for a in range(min(-1,int(x/s)-1),max(1,int(x/s)+1)+1)])
        ax.set_yticks([a*t for a in range(min(-1,int(y/t)-1),max(1,int(y/t)+1)+1)])
        curve([0,x,x],[0,0,y],TEAL,'--')
        dots([x],[y])
        ax.margins(.07)
    if i==44:
        rule,xs=z
        ys=[table_value(rule,x) for x in xs]
        if j not in (11,14):
            xt=grid(min(xs),max(xs))
            curve(xt,[table_value(rule,x) for x in xt])
        dots(xs,ys)
        ax.set_xticks(xs)
    if i==45:
        a,b,c,d=z
        r=c-a
        if r:
            m=(d-b)/r
            xs=[0 if j>10 else min(a,c,0)-.15*abs(r),max(a,c,0)+.15*abs(r)]
            curve(xs,[b+m*(x-a) for x in xs])
            curve([a,c,c],[b,b,d],GRAY,'--')
        else:
            ax.axvline(a,color=TEAL)
            ax.set_xlim(a-2,a+2)
        dots([a,c],[b,d])
    if i in (46,47):
        a,h,k=z[:3]
        d=1 if i==46 else z[3]
        fn=lambda x:k+a*(abs(x-h) if i==46 else (x-h)**2)
        xs=[h+v*d for v in [-2,-1,0,1,2]]
        xt=grid(xs[0],xs[-1])
        curve(xt,[fn(t) for t in xt])
        ax.axvline(h,color=GRAY,lw=.8,ls='--')
        dots(xs,[fn(t) for t in xs],TEAL)
        dots([h],[k])
        ax.set_xticks(xs)
    if i==48:
        a,r,t=z
        xs=list(range(t+1))
        if j<=10:
            xt=grid(0,t)
            curve(xt,[a*r**u for u in xt])
        else:
            ax.vlines(xs,0,[a*r**u for u in xs],color=TEAL,linewidth=1.25)
        dots(xs,[a*r**u for u in xs])
        ax.set_xticks(xs)
    if i==49:
        kind,h,a,b=z
        if kind=='hole':
            # Leave the excluded coordinate out of both line segments.
            left=0 if j>10 else h-3
            for xs in ([left,h-.002],[h+.002,h+3]):
                curve(xs,[a*x+b for x in xs])
            dots([h],[a*h+b],RUST,True)
        else:
            ax.axvline(h,color=RUST,ls='--',lw=1)
            ax.axhline(b,color=GRAY,ls=':',lw=1)
            for d in ([1] if j>10 else [-1,1]):
                xs=[h+d*v for v in grid(.25,4)]
                curve(xs,[a/(x-h)+b for x in xs])
                dots([h+d,h+2*d],[a/d+b,a/(2*d)+b])
            if j>10:ax.set_xlim(h-.2,h+4.2)
    if i==50:
        m,b,r,c=z
        x=(c-b)/(m-r) if m!=r else 0
        xs=[0,max(4,1.6*x)] if j>10 else [min(0,x)-2,max(0,x)+2]
        curve(xs,[m*t+b for t in xs])
        curve(xs,[r*t+c for t in xs],RUST,'--')
        if m!=r:dots([x],[m*x+b],'#293849')
    if i==51:
        h,m,b,r,c=z
        for left,right,s,f,col in [(0 if j>10 else h-2,h,m,b,TEAL),(h,h+2,r,c,RUST)]:
            curve([left,right],[s*left+f,s*right+f],col)
        if m*h+b!=r*h+c:dots([h],[m*h+b],TEAL,True)
        dots([h],[r*h+c])
        ax.set_xticks([h-2,h-1,h,h+1,h+2])
    if i==52:
        xs,ys,m,b,k=z
        curve([min(xs),max(xs)],[m*min(xs)+b,m*max(xs)+b],GRAY,'--')
        dots(xs,ys,TEAL)
        x=xs[k]
        curve([x,x],[m*x+b,ys[k]],RUST)
        dots([x],[ys[k]])
    if i==53:
        m,a,T,s,q=z
        ts=grid(0,T,180)
        curve(ts,[wave(z,t) for t in ts])
        ts=grid(0,T,s)
        curve(ts,[wave(z,t) for t in ts],RUST,'--')
        dots(ts,[wave(z,t) for t in ts])
        if s<=5:ax.set_xticks(ts)
    if i==54:
        h,k,a,b,d,q=z
        xy=[point(z,t) for t in grid(0,4)]
        curve(*zip(*xy))
        ax.set_aspect('equal',adjustable='datalim')
        ax.set_autoscale_on(True)
        dots([h],[k],GRAY)
        x,y=point(z,q)
        curve([h,x],[k,y],GRAY,'--')
        dots([x],[y])
        # Direction at the first eighth-turn, away from the selected point.
        v=.5 if q!=.5 else 2.5
        ax.annotate('',xy=point(z,v+.14),xytext=point(z,v-.14),
                    arrowprops={'arrowstyle':'->','color':TEAL,'lw':1.2})
