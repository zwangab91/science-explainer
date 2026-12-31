# How fast the arm's swing died down: extreme points read by Cavendish, experiment VI, 6 September 1797
for r in ([13.1,18.4,13.4],[13.6,17.6,13.8,17.4,14.0,17.2],[25.8,17.5,25.4,18.1,25.0]):
    a=[abs(x-y) for x,y in zip(r,r[1:])];print([round(q/p,3) for p,q in zip(a,a[1:])],round((a[-1]/a[0])**(1/(len(a)-1)),3))
