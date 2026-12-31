"""First-principles check of every number in the film. Atomic game, 4000 drivers, integer exact arithmetic (hundredths of a minute)."""
N=4000;HW=4500  # highway 45.00 min; a narrow bridge with n cars costs n/100 min = n hundredths
def cost(r,n,s,x): # loads after the choice is counted
    a=n+x;b=s+x
    return {'N':a+HW,'S':b+HW,'X':a+b}[r]
def dev(state,frm,to):
    d=dict(zip('NSX',state));d[frm]-=1;d[to]+=1;return cost(to,d['N'],d['S'],d['X'])
def is_ne(st,routes):
    return all(dev(st,f,t)>=cost(f,*st) for f in routes if dict(zip('NSX',st))[f]>0 for t in routes if t!=f)
print('all north:',cost('N',N,0,0)/100,' empty south:',cost('S',N,0,0)/100)
ne=[n for n in range(N+1) if is_ne((n,N-n,0),'NS')];print('no shortcut, equilibria (north count):',ne,'time',cost('N',2000,2000,0)/100)
print('one driver switches N->S from 2000/2000:',dev((2000,2000,0),'N','S')/100)
print('first shortcut driver:',dev((2000,2000,0),'N','X')/100)
eq=[(n,s,N-n-s) for n in range(N+1) for s in range(N+1-n) if is_ne((n,s,N-n-s),'NSX')];print('with shortcut, all 8,006,001... splits searched; equilibria:',len(eq),eq[:5])
print('everyone on shortcut:',cost('X',0,0,N)/100,' go back alone:',dev((0,0,N),'X','N')/100)
# strict dominance: shortcut replaces a 45.00 highway by the other bridge, <=40.00
tot=lambda n,s,x:n*cost('N',n,s,x)+s*cost('S',n,s,x)+x*cost('X',n,s,x)
best=min((tot(n,s,N-n-s),n,s,N-n-s) for n in range(0,N+1,10) for s in range(0,N+1-n,10));print('social optimum with shortcut (step 10): avg',best[0]/N/100,best[1:])
# on-screen counters while drivers migrate
for x in (0,1000,2700,4000):
    o=(N-x)//2;print('shortcut drivers',x,'shortcut',cost('X',o,o,x)/100,'old routes',cost('N',o,o,x)/100)
# best-response dynamics from everyone north
import random;random.seed(1);n=N;mv=0
while dev((n,N-n,0),'N','S')<cost('N',n,N-n,0):n-=1;mv+=1
print('best-response from all-north stops at',n,N-n,'after',mv,'moves')
# penalty: score prob if keeper guesses wrong/right
import itertools
A=[[.58,.95],[.93,.70]] # made-up scoring chances with the right ordering: rows kicker L,R ; cols keeper L,R
pure=[(i,j) for i in(0,1) for j in(0,1) if A[i][j]>=A[1-i][j] and A[i][j]<=A[i][1-j]];d=A[0][0]-A[0][1]-A[1][0]+A[1][1]
print('penalty pure equilibria',pure,' mixed kicker L',round((A[1][1]-A[1][0])/d,3),'keeper L',round((A[1][1]-A[0][1])/d,3))
# side of road
C=[[1,0],[0,1]];print('drive-side pure equilibria',[(i,j) for i in(0,1) for j in(0,1) if C[i][j]>=C[1-i][j] and C[i][j]>=C[i][1-j]])
