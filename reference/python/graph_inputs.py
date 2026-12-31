"""Example parameters for the guide to functions and graphing, cards 43–54."""
from math import sqrt, sin, pi, cos

# Each row lists ten mathematical cases followed by five applied cases.
# Read the data for a single case with parameters(card_number, example_number).
DATA = {
    # x, y, horizontal tick interval, vertical tick interval
    43: [(3,2,1,1),(-2,3,1,1),(-3,-2,1,1),(2,-3,1,1),(0,4,1,2),
         (-8,0,2,1),(0,0,1,1),(1.5,-1,.5,.5),(30,2,10,1),(-5,40,5,10),
         (15,60,5,20),(4,250,1,50),(-6,4,2,2),(30,-2,10,1),(1.5,12,.5,4)],
    # Python expression and sample inputs
    44: [('x',[-2,-1,0,1,2]),('2*x+1',[-1,0,1,2]),('5-2*x',[0,1,2,3]),
         ('x**2',[-2,-1,0,1,2]),('x**3',[-2,-1,0,1,2]),('abs(x)',[-3,-1,0,1,3]),
         ('math.sqrt(x)',[0,1,4,9,16]),('1/x',[1,2,4,8]),('3',[0,1,2,3]),
         ('2**x',[-2,-1,0,1,2]),('3*x',[0,1,2,3,4]),('x**2',[1,2,3,4]),
         ('12-2*x',[0,1,2,3,4]),('60/x',[1,2,3,4,6]),('32+1.8*x',[0,5,10,15])],
    # x1, y1, x2, y2
    45: [(0,0,3,6),(-1,4,2,-2),(2,3,6,3),(2,1,2,5),(4,1,0,-1),
         (-3,-1,-1,3),(1,5,3,6),(0,-2,2,0),(-2,3,2,1),(.5,1.5,1.5,4.5),
         (2,10,6,26),(1,44,5,20),(10,8,30,18),(0,20,3,20),(2,80,5,200)],
    # a, h, k for a |x-h| + k
    46: [(1,0,0),(1,2,0),(1,-2,0),(1,0,3),(1,0,-2),(2,0,0),(.5,0,0),
         (-1,0,0),(-2,1,3),(.5,-2,1),(1,5,0),(2,4,3),(1,20,0),(-1,5,5),(.5,8,1)],
    # a, h, k, step d for a (x-h)^2 + k
    47: [(1,0,0,1),(1,2,0,1),(1,-2,1,1),(-1,0,4,1),(2,1,-2,1),
         (.25,0,0,2),(-.5,2,2,1),(1,1,-1,1),(-2,-1,-1,1),(.5,.5,1,.5),
         (-1,3,9,1.5),(1,4,0,1),(.5,0,2,2),(2,5,10,1),(-.25,4,4,2)],
    # initial amount, ratio, final period
    48: [(1,2,3),(2,.5,4),(3,3,3),(5,1,4),(1,1.1,5),(-2,2,3),
         (-4,.5,3),(.25,2,4),(9,1/3,3),(4,1.5,4),(20,2,4),(500,.9,3),
         (100,1.05,4),(80,.5,3),(4,3,3)],
    # kind of exclusion, h, a, b. Hole on ax+b at x=h or pole on a/(x-h)+b.
    49: [('hole',1,1,1),('hole',-2,1,-1),('hole',0,2,3),('hole',3,-1,5),
         ('hole',-1,0,2),('pole',0,1,0),('pole',2,1,0),('pole',-1,-2,1),
         ('pole',0,.5,3),('pole',1,3,-1),('pole',0,12,0),('pole',0,60,0),
         ('pole',2,8,1),('hole',2,1,2),('hole',1,2,4)],
    # slopes and intercepts m1,b1,m2,b2
    50: [(1,0,-1,4),(2,1,0,7),(1,2,1,-3),(.5,1,.5,1),(1,0,3,0),
         (-1,-2,1,2),(.5,2,-.5,3),(3,-1,-1,1),(0,2,0,1),(-2,3,-1,1),
         (2,8,4,0),(3,0,1,10),(-2,20,1,2),(5,5,3,15),(12,0,8,20)],
    # cutoff, left slope and intercept, right slope and intercept
    51: [(0,0,-1,0,1),(0,-1,0,1,0),(1,1,0,0,3),(-1,0,2,-1,1),
         (2,2,0,1,2),(0,1,2,-1,2),(-2,1,0,1,1),(.5,0,1,0,0),
         (3,-1,4,0,0),(0,2,-1,0,-1),(3,0,5,0,8),(4,2,0,1,4),
         (5,0,0,2,-10),(4,-2,8,0,0),(2,1,0,0,2)],
    # observed x and y, reference slope/intercept, point index
    52: [([0,1,2,3],[0,1,2,3],1,0,2),([0,1,2,3],[0,3,4,6],2,0,1),
         ([0,1,2,3],[5,4,2,2],-1,5,2),([-2,-1,0,1,2],[4,1,0,1,4],0,2,2),
         ([0,1,2,3,4],[1,2,3,9,5],1,1,3),([1,1,2,2],[2,4,4,6],2,0,1),
         ([0,1,2,3],[3,4,3,2],0,3,3),([0,1,3,6],[2,3,4,5],.5,2,1),
         ([-2,-1,0,1],[-4,-1,0,2],2,0,1),([0,1,2,3,4],[1,2,4,8,16],3,0,4),
         ([1,2,3,4],[12,21,35,42],10,2,2),([0,1,2,3],[20,17,16,13],-2,20,1),
         ([1,2,4,5],[18,23,33,39],5,13,3),([1,2,3,4],[5,10,14,20],5,0,2),
         ([0,1,2,3],[9,12,13,18],3,9,2)],
    # offset, amplitude, period, equal intervals per period, phase in quarter turns
    53: [(0,1,4,4,0),(0,1,4,8,0),(0,1,4,2,0),(0,1,4,1,0),(0,1,4,2,1),
         (0,2,4,4,0),(3,1,4,8,0),(0,1,2,8,0),(0,1,8,4,-1),(0,2,3,3,0),
         (20,4,24,8,-1),(2,1,12,4,0),(100,20,60,2,0),(50,10,20,8,1),(5,2,10,5,0)],
    # center x,y, horizontal radius, vertical radius, orientation, quarter turns
    54: [(0,0,1,1,1,1),(0,0,2,2,1,2),(0,0,3,1,1,1),(0,0,1,2,1,3),
         (2,1,2,1,1,0),(-1,0,2,1,-1,1),(1,-1,3,2,1,4),(0,0,2,1,1,.5),
         (0,1,2,2,1,1.5),(0,0,1,.5,-1,3),(10,10,8,8,1,1),(0,0,4,2,1,2),
         (5,4,3,2,-1,1),(3,3,2,2,1,.5),(0,0,5,3,1,3)]
}

# Only applied cases need units different from the default mathematical axes.
AXES = {
    43: [('time (min)','volume (L)'),('files','size (MB)'),('east (m)','north (m)'),
         ('time (min)','temp. (°C)'),('time (h)','distance (km)')],
    44: [('tickets','cost ($)'),('side (m)','area (m²)'),('time (min)','volume (L)'),
         ('workers','time (h)'),('temp. (°C)','temp. (°F)')],
    45: [('time (s)','position (m)'),('time (min)','volume (L)'),('units','cost ($)'),
         ('time (h)','temp. (°C)'),('time (s)','data (MB)')],
    46: [('position (km)','gap (km)'),('time (h)','fee ($)'),('temp. (°C)','error (°C)'),
         ('time (s)','height (m)'),('time (min)','cost ($)')],
    47: [('time (s)','height (m)'),('setting','loss'),('offset (m)','height (m)'),
         ('setting','cost ($)'),('position (m)','height (m)')],
    48: [('round','copies'),('year','value ($)'),('year','index'),('layer','light (%)'),
         ('stage','tasks')],
    49: [('workers','time (h)'),('speed (km/h)','time (h)'),('rate (MB/s)','time (s)'),
         ('side (m)','slope (m)'),('time (s)','speed (m/s)')],
    50: [('hours','cost ($)'),('weeks','savings ($)'),('time (min)','volume (L)'),
         ('distance (km)','cost ($)'),('items','amount ($)')],
    51: [('time (h)','price ($)'),('time (h)','cost ($)'),('distance (km)','fee ($)'),
         ('time (min)','volume (L)'),('time (s)','distance (m)')],
    52: [('size (MB)','latency (ms)'),('time (h)','temp. (°C)'),('pages','time (s)'),
         ('time (min)','distance (m)'),('jobs','runtime (s)')],
    53: [('time (h)','temp. (°C)'),('time (h)','height (m)'),('time (s)','load (W)'),
         ('time (s)','level (%)'),('time (s)','height (cm)')],
    54: [('east (m)','height (m)'),('east (m)','north (m)'),('x (cm)','y (cm)'),
         ('x (m)','y (m)'),('east (km)','north (km)')]
}

def parameters(i,j):
    return DATA[i][j-1]

def axis_names(i,j):
    return AXES[i][j-11] if j>10 else ('t','y') if i in (48,53) else ('x','y')

def table_value(rule,x):
    rules={'x':lambda x:x,'2*x+1':lambda x:2*x+1,'5-2*x':lambda x:5-2*x,
           'x**2':lambda x:x**2,'x**3':lambda x:x**3,'abs(x)':abs,
           'math.sqrt(x)':sqrt,'1/x':lambda x:1/x,'3':lambda x:3,'2**x':lambda x:2**x,
           '3*x':lambda x:3*x,'12-2*x':lambda x:12-2*x,'60/x':lambda x:60/x,
           '32+1.8*x':lambda x:32+1.8*x}
    return rules[rule](x)

def wave(params,t):
    m,a,period,steps,q=params
    z=m+a*sin(2*pi*t/period+q*pi/2)
    return 0 if abs(z)<1e-12 else z

def point(params,q):
    h,k,a,b,d,_=params
    x,y=h+a*cos(pi*q/2),k+d*b*sin(pi*q/2)
    return tuple(0 if abs(z)<1e-12 else z for z in (x,y))
