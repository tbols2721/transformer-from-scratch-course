"""Plots for cards 29 through 42. Each function draws on a supplied Matplotlib Axes."""
from math import cos, exp, factorial, hypot, pi, sin
from calc_inputs import calc_input

TEAL = "#006e6b"
RUST = "#b84c1a"
SLATE = "#506682"

def grid_points(left, right, count=101):
    """Sample a closed interval with a fixed number of equally spaced points."""
    return [left + (right-left)*k/(count-1) for k in range(count)]

def graph_calc(ax, i, j):
    """Draw one case. Both card and example numbers start at one."""
    params = calc_input(i,j)
    xlabel, ylabel = 'x', 'f(x)'
    def line(f, lo, hi, color=TEAL, **style):
        xs = grid_points(lo,hi)
        ax.plot(xs, [f(x) for x in xs], color=color, **style)
    def mark(x,y, hollow=False, color=RUST):
        ax.plot(x,y,'o',markersize=4.6,markerfacecolor='white' if hollow else color,
                markeredgecolor=color,markeredgewidth=1.2,zorder=7)
    def tangent(f,x,slope,radius):
        line(f,x-radius,x+radius)
        line(lambda u: f(x)+slope*(u-x),x-radius*.76,x+radius*.76,
             color=RUST,linestyle='--',linewidth=1.35)
        mark(x,f(x))
    def legend():
        ax.legend(loc='best',fontsize='small',borderpad=.25,
                  framealpha=.93,edgecolor='none',handlelength=1.65)
    def zero():
        ax.axhline(0, color=SLATE, linewidth=.65, zorder=1)
    def annotate(x,y,text):
        ax.annotate(text,(x,y),xytext=(0,6),textcoords='offset points',
                    ha='center',color=RUST,fontsize='small')
    def units(xy):
        return xy[j-11] if j>10 else (xlabel,ylabel)

    if i==29:
        a,b=params
        if j==10:
            line(lambda x:-2,-1,0)
            line(lambda x:2,0,1)
            mark(0,-2,True)
            mark(0,2)
            ax.set_ylim(-3,3)
        else:
            # The extension traces the line. Its open circle removes the one excluded input.
            line(lambda x:x+a+b,a-1,a+1)
            mark(a,2*a+b,True)
        xlabel,ylabel=units([('side (cm)','area rate (cm²/cm)'),('load','delay rate (ms/unit)'),
                             ('time (s)','velocity (m/s)'),('scale','rate (MB/unit)'),
                             ('side (in)','area rate (in²/in)')])
    elif i==30:
        a,b,c,t=params
        tangent(lambda x:a*x*x+b*x+c,t,2*a*t+b,1.5)
        xlabel,ylabel=units([('time (s)','position (m)'),('side (m)','area (m²)'),
                             ('time (s)','volume (MB)'),('time (s)','height (m)'),
                             ('mass (kg)','cost ($)')])
    elif i in (31,32):
        a,b,c,x,y=params
        f=lambda u,v:a*u*u+b*u*v+c*v*v
        gx,gy=2*a*x+b*y,b*x+2*c*y
        if i==31:
            tangent(lambda u:f(u,y),x,gx,1.7)
            xlabel,ylabel=units([('width (m)','area (m²)'),('offset (m)','loss (m²)'),
                                 ('prediction','loss'),('load','time (s)'),('mass (kg)','cost ($)')])
        else:
            # Contours show equal function values. Keep equal scales so arrow angles are meaningful.
            xs=grid_points(x-2.6,x+2.6,61)
            ys=grid_points(y-1.5,y+1.5,41)
            table=[[f(u,v) for u in xs] for v in ys]
            ax.contour(xs,ys,table,levels=9,colors=TEAL,linewidths=.8,linestyles='solid')
            ax.set_aspect('equal',adjustable='box')
            length=hypot(gx,gy)
            if length:
                ax.annotate('', (x+gx/length,y+gy/length),xytext=(x,y),
                            arrowprops=dict(arrowstyle='->',color=RUST,lw=1.9))
            else:
                annotate(x,y,'zero gradient')
            mark(x,y)
            xlabel,ylabel='x','y'
            xlabel,ylabel=units([('offset x (m)','offset y (m)'),('width (m)','height (m)'),
                                 ('prediction','target'),('east (m)','north (m)'),('weight x','weight y')])
    elif i==33:
        m,b,k,t=params
        f=lambda x:(m*x+b)**k
        slope=k*(m*t+b)**(k-1)*m
        tangent(f,t,slope,min(.95,.8*abs(t)) if j>10 else 1)
        xlabel,ylabel=units([('time (years)','area (m²)'),('time (s)','volume (cm³)'),
                             ('weight x','loss'),('input x','power index'),('scale x','area (in²)')])
    elif i==34:
        a,target,w,eta=params
        f=lambda x:a*(x-target)**2
        new=w-eta*2*a*(w-target)
        radius=max(1,1.22*abs(w-target),1.22*abs(new-target))
        line(f,target-radius,target+radius)
        if new!=w:
            ax.annotate('', (new,f(new)), xytext=(w,f(w)),
                        arrowprops=dict(arrowstyle='->',color=RUST,lw=1.6))
            mark(w,f(w),True)
            mark(new,f(new))
        else:
            mark(w,f(w))
            annotate(w,f(w),'no change')
        xlabel,ylabel='weight w','loss'
        if j>10:
            xlabel=['offset','forecast','gain','position (px)','duration (s)'][j-11]
    elif i==35:
        k,d,b,c,t=params
        base=lambda x:k*x**(d+1)/(d+1)+b*x
        lo,hi=(0,t*1.08) if j>10 else (min(-1,t-.5),max(1,t+.5))
        line(lambda x:base(x)+c,lo,hi,label=f'C = {c}')
        line(lambda x:base(x)+(c+2),lo,hi,color=SLATE,linestyle='--',label=f'C = {c+2}')
        mark(t,base(t)+c)
        legend()
        ylabel='F(x)'
        xlabel,ylabel=units([('time (min)','water (L)'),('time (s)','items'),
                             ('time (s)','distance (m)'),('time (s)','energy (J)'),('time (h)','mass (kg)')])
    elif i==36:
        m,b,start,stop=params
        f=lambda x:m*x+b
        lo,hi=sorted((start,stop))
        xs=grid_points(lo,hi)
        ys=[f(x) for x in xs]
        zero()
        if lo==hi:
            line(f,lo-.5,hi+.5)
            mark(lo,f(lo))
        else:
            ax.fill_between(xs,ys,0,where=[y>=0 for y in ys],color=TEAL,alpha=.23,interpolate=True)
            ax.fill_between(xs,ys,0,where=[y<0 for y in ys],color=RUST,alpha=.25,interpolate=True)
            ax.plot(xs,ys,color=TEAL)
            if stop<start:
                ax.invert_xaxis()
        xlabel,ylabel=units([('time (s)','rate (MB/s)'),('time (min)','rate (L/min)'),
                             ('time (s)','power (J/s)'),('extension (m)','force (N)'),('time (h)','flow (kg/h)')])
    elif i==37:
        k,d,b,start,stop,count,frac=params
        f=lambda x:k*x**d+b
        dx=(stop-start)/count
        edges=[start+r*dx for r in range(count)]
        xs=[edge+frac*dx for edge in edges]
        ys=[f(x) for x in xs]
        ax.bar(edges,ys,width=dx,align='edge',color='#c2e1db',edgecolor=TEAL,linewidth=.9)
        line(f,start,stop,color=RUST)
        ax.scatter(xs,ys,s=10,color=RUST,zorder=5)
        zero()
        xlabel,ylabel=units([('time (s)','rate (MB/s)'),('time (min)','rate (L/min)'),
                             ('time (s)','power (W)'),('distance (m)','width (m)'),('time (s)','velocity (m/s)')])
    elif i==38:
        k,d,b,start,stop,c=params
        f=lambda x:k*x**(d+1)/(d+1)+b*x+c
        lo,hi=sorted((start,stop))
        line(f,lo if hi>lo else lo-1,hi if hi>lo else hi+1)
        if start!=stop:
            ax.plot([start,stop,stop],[f(start),f(start),f(stop)],'--',lw=1,color=SLATE)
            mark(start,f(start),True)
        mark(stop,f(stop))
        ylabel='F(x)'
        xlabel,ylabel=units([('time (min)','volume (L)'),('time (s)','position (m)'),
                             ('time (s)','content (MB)'),('distance (m)','work (J)'),('time (h)','mass (kg)')])
    elif i==39:
        a,r,k=params
        xs=list(range(1,k+1))
        ys=[sum(a*r**v for v in range(q)) for q in xs]
        ax.bar(xs,ys,color=TEAL,width=.65)
        ax.set_xticks(xs)
        zero()
        if abs(r)<1:
            ax.axhline(a/(1-r),color=RUST,linestyle='--',linewidth=1.1)
        ax.scatter(xs,ys,s=7,color=TEAL,zorder=5)
        xlabel,ylabel='terms included','partial sum'
        if j>10:
            ylabel=['size (MB)','time (min)','expected jobs','thickness (mm)','time (s)'][j-11]
    elif i==40:
        x,a,k=params
        poly=lambda u:exp(a)*sum((u-a)**v/factorial(v) for v in range(k+1))
        lo,hi=min(x,a)-.65,max(x,a)+.65
        line(exp,lo,hi,label='exp')
        line(poly,lo,hi,color=RUST,linestyle='--',label=f'degree {k}')
        mark(x,poly(x))
        legend()
        xlabel,ylabel='input x','value'
    elif i==41:
        x,y=params
        size=max(1,abs(x),abs(y))
        # Use the same length for one unit on both axes.
        ax.set_aspect('equal',adjustable='box')
        ax.set_xlim(min(0,x)-.45*size,max(0,x)+.45*size)
        ax.set_ylim(min(0,y)-.24*size,max(0,y)+.24*size)
        zero()
        ax.axvline(0,color=SLATE,linewidth=.65)
        if x or y:
            ax.plot([0,x,x],[0,0,y],'--',lw=.85,color=SLATE)
            ax.annotate('',(x,y),xytext=(0,0),arrowprops=dict(arrowstyle='->',color=TEAL,lw=1.7))
        mark(x,y)
        xlabel,ylabel='real','imaginary'
        xlabel,ylabel=units([('east (m)','north (m)'),('real (mV)','imaginary (mV)'),
                             ('right (px)','up (px)'),('east (m)','north (m)'),('real (V)','imaginary (V)')])
    elif i==42:
        c,a,b,d,e,h=params
        f=lambda x:c+a*cos(x)+b*sin(x)+d*cos(2*x)+e*sin(2*x)
        lo=min(h*pi,0)
        line(f,lo,lo+2*pi)
        ax.axhline(c,color=SLATE,lw=.8,linestyle='--')
        mark(h*pi,f(h*pi))
        xlabel,ylabel='phase (rad)','sum'
        if j>10:
            ylabel=['temp. (°C)','rate (/s)','offset (mm)','level (m)','load (kW)'][j-11]
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    # Fix tick locations before layout so narrow figures keep room for their labels.
    if i not in (32,41):
        from matplotlib.ticker import MaxNLocator, FixedLocator
        for axis, limits in ((ax.xaxis, ax.get_xlim()), (ax.yaxis, ax.get_ylim())):
            if i==39 and axis is ax.xaxis:
                continue
            low, high = sorted(limits)
            ticks = MaxNLocator(nbins=5 if axis is ax.xaxis else 4).tick_values(low, high)
            axis.set_major_locator(FixedLocator([v for v in ticks if low <= v <= high]))
