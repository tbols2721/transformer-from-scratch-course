"""Plot one numeric trace. Each example supplies its own data dictionary."""
import math
from itertools import accumulate
from operator import mul
from matplotlib.ticker import MaxNLocator

def graph_first(ax, i, j, data):
    blue = '#006e6b'
    gold = '#b84c1a'
    grey = '#506682'
    def axes(x, y):
        ax.set_xlabel(x)
        ax.set_ylabel(y)

    def curve(f, lo, hi, x, y):
        grid = [lo + (hi-lo)*r/150 for r in range(151)]
        ax.plot(grid, [f(t) for t in grid], color=blue)
        ax.scatter([x], [y], color=gold, zorder=4)
        ax.axvline(x, lw=.75, color=grey, ls=':')
        ax.axhline(y, lw=.75, color=grey, ls=':')

    def table(A, sel=None):
        ax.grid(False)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_frame_on(False)
        h, w = len(A), len(A[0])
        cells = ax.table(cellText=A, cellLoc='center', bbox=[.12, .06, .76, .88])
        cells.auto_set_font_size(False)
        cells.set_fontsize(8)
        for (r,c), cell in cells.get_celld().items():
            cell.set_edgecolor('white')
            cell.set_facecolor(blue if (r,c)==sel else '#dceee9')
            if (r,c)==sel:
                cell.get_text().set_color('white')

    if i==1:
        xs, ys = data['xs'], data['ys']
        ax.scatter(xs, [0]*len(xs), facecolors='white', edgecolors=grey)
        ax.scatter(ys, [0]*len(ys), color=blue, zorder=4)
        ax.set_xticks(xs)
        ax.set_yticks([])
        ax.set_xlabel('Filled points pass the test')
    elif i==2:
        a,b,c,x = (data[k] for k in 'abcx')
        f = lambda z: a*z*z + b*z + c
        if j in (13,14):
            xx = list(range(int(x)+2))
            ax.scatter(xx,[f(u) for u in xx],color=blue)
            ax.scatter([x],[f(x)],color=gold,zorder=3)
        else:
            curve(f,0 if j>10 else min(0,x)-1,max(0,x)+1,x,f(x))
        axes('input x', 'f(x)')
    elif i==3:
        m,b,x = (data[k] for k in 'mbx')
        if j in (14,15):
            xx = list(range(int(x)+1))
            ax.scatter(xx,[m*u+b for u in xx],color=blue,s=5)
            ax.scatter([x],[m*x+b],color=gold,zorder=4)
        else:
            curve(lambda t: m*t+b,0 if j>10 else min(0,x)-.5,max(0,x)+.5,x,m*x+b)
        ax.scatter([0],[b],marker='s',color=grey)
        axes('input x','height y')
    elif i==4:
        k,x=data['k'],data['x']
        ns=list(range(min(k,1 if x==0 else 0),max(k,1)+1))
        ax.scatter(ns,[x**r for r in ns],color=blue)
        ax.set_xticks(ns)
        axes('integer exponent', 'power')
    elif i==5:
        x,k,y=data['x'],data['k'],data['y']
        curve(lambda z:z**k, min(y*1.07,0),max(.1,y*1.07),y,x)
        axes('candidate root','candidate to power k')
    elif i==6:
        a,b,y=data['a'],data['b'],data['y']
        curve(lambda z:a**z, min(y,0)-.1,max(y,0)+.1,y,b)
        axes('exponent','power')
    elif i in (7,8):
        v=data['v']
        ax.plot(range(len(v)),v,marker='o')
        ax.set_xticks(range(len(v)))
        axes('terms processed','total' if i==7 else 'product')
    elif i==9:
        terms=data['terms']
        ax.bar(range(len(terms)),terms,color=[blue if t>=0 else gold for t in terms])
        ax.axhline(0, color=grey, lw=.7)
        ax.set_xticks(range(len(terms)))
        axes('k', 'signed term')
    elif i==10:
        m,r=data['m'],data['r']
        ax.grid(False)
        ax.set_axis_off()
        ax.set_aspect('equal')
        for t in range(m):
            angle=2*math.pi*t/m
            x,y=math.sin(angle),math.cos(angle)
            ax.scatter(x,y,color=gold if r==t else blue,s=30 if r==t else 6)
            if m<=12 or t==r or t%4==0:
                ax.text(x*1.28,y*1.28,str(t),ha='center',va='center',fontsize=7)
        ax.text(0,0,str(r),color=gold,ha='center',va='center',fontsize=13)
        ax.set(xlim=(-1.45,1.45),ylim=(-1.45,1.45))
    elif i==11:
        a,b=data['a'],data['b']
        ax.bar(['before','after'],[a,b],color=[grey,blue],width=.5)
        ax.axhline(0,color=grey,lw=.8)
        ax.set_ylabel('reading')
    elif i in (12,14,16,17):
        xs,ys,v=data['xs'],data['ys0'],data['v']
        if len(xs)==2 and i!=16 and j<=10 or (len(xs)==2 and (i==17 or (i==12 and j==11))):
            colors=[blue, gold]
            for k,(x,y) in enumerate([xs,v] if i!=17 else [xs]):
                ax.annotate('',(x,y),(0,0),arrowprops=dict(arrowstyle='->',color=colors[k],lw=1.6))
                ax.scatter([0,x],[0,y],s=10,color=colors[k])
            if i==17:
                ax.plot([0,x,x],[0,0,y],':',color=gold)
            else:
                ax.set_title('Teal input   /   orange result',fontsize=7)
            ax.margins(.21)
            ax.set_aspect('equal',adjustable='datalim')
            axes('first coordinate','second coordinate')
        else:
            ax.bar(range(1,len(v)+1),v,color=[blue if t>=0 else gold for t in v])
            ax.set_xticks(range(1,len(v)+1))
            axes('coordinate', 'product' if i==16 else 'square' if i==17 else 'output')
    elif i in (13,18):
        table(data['a'],(data['r']-1,data['c']-1))
        ax.set_xlabel('Selected table entry')
    elif i==15:
        v=data['v']
        ax.bar(range(1,len(v)+1),v,color=[blue if t>=0 else gold for t in v])
        ax.set_xticks(range(1,len(v)+1))
        ax.axhline(0,color=grey,lw=.7)
        ax.scatter([t+1 for t,val in enumerate(v) if val==0],[0]*v.count(0),color=gold,s=16,zorder=3)
        axes('source position','contribution')
    elif i==19:
        table(data['b'],(data['c'],data['r']))
        ax.set_xlabel('Transposed table')
    elif i==20:
        table(data['v'],(0,0))
        ax.set_xlabel('Product matrix')

    if j>10:
        units={
            2:[('side (m)','area (m²)'),('Celsius','Fahrenheit'),('boxes','dollars'),('minutes','seconds'),('side (cm)','area (cm²)')],
            3:[('miles','fare ($)'),('time (min)','volume (L)'),('time (s)','data (MB)'),('pages','bill ($)'),('records','bytes')],
            11:[('','delay (ms)'),('','jobs'),('','temp (°C)'),('','free GB'),('','distance (km)')],
            16:[('item','cost ($)'),('job','cost ($)'),('package','mass (kg)'),('part','time (min)'),('feature','score term')],
            15:[('source','points'),('source','$/kg term'),('sensor','°C term'),('sample','ms term'),('source','feature term')]
        }
        if i in units:
            axes(*units[i][j-11])
