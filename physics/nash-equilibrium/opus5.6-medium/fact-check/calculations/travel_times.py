# REWRITTEN: two narrow bridges cost cars/100 minutes, two highways cost 45 minutes, 4,000 drivers
N=4000
def t(n,s,x): return dict(north=(n+x)/100+45,south=(s+x)/100+45,shortcut=(n+x)/100+(s+x)/100)
print('all north',t(N,0,0)['north'],'empty south',t(N,0,0)['south']);print('split evenly',t(2000,2000,0)['north'],'one switches',t(1999,2001,0)['south'])
print('first on the shortcut',round(t(2000,1999,1)['shortcut'],2),'all on it',t(0,0,N)['shortcut'],'going back alone',t(1,0,N-1)['north'])
print('minutes on screen against drivers: 81 and 49 ->',(81-45)*100,(49-45)*100,'; 66 and 64 ->',(66-45)*100,(64-45)*100)
