from scenes2 import *
def title(t):
    text('Quantum fluctuations',0,.03,104,env(t,22.9,25.3,.7,.7),(.95,.94,.9),300,3)
def open_title(t):text('Quantum fluctuations',0,-.74,92,env(t,.5,4.6,.8,.7),(.95,.94,.9),300,3)
SC=[(open_title,-1,5,.1,.1),(box,-1,22.9,.0,.7),(title,22.6,25.6,.3,.3),(ball_a,24.8,39.4,.8,.7),(squeeze,38.9,49.0,.6,.6),(ball_b,48.4,84.6,.7,.7),(helium,83.9,103.6,.7,.7),
(lambda t:box(t,'f1'),103.0,109.9,.7,.8),(field,109.1,140.6,.8,.7),(zoomf,139.9,145.1,.7,.6),(myth,144.3,159.4,.6,.7),(ligo,159.4001,182.0,.8,.8),(cmb,181.8,203.2,.4,1.2),(web,202.0,213.3,1.2,.9),(gal,212.3,223.9,.9,.45),
(ball_e,223.4,224.75,.4,.25),(lambda t:helium(t,True),224.5,225.75,.25,.25),(lambda t:field(t,True),225.5,227.7,.25,.6),(lambda t:box(t,'end'),227.0,235.9,.7,.9),(endt,235.3,239.6,.3,.2)]
def frame(T_):
    RR.t=T_;t=float(WP(T_));L=[]
    for f,a,b,i,o in SC:
        if a<=t<b:
            w=float(min(ss(a,a+i,t) if i else 1,1-ss(b-o,b,t)))
            if w>.002:L.append((lambda f=f:f(t),w))
    w=float(min(ss(170.7,171.5,T_),1-ss(179.0,179.8,T_)))
    if w>.002:L.append((lambda:sampling(T_),w))
    return compose(L,int(T_*30))
