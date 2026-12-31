import math
G=6.6743e-11;gr=6.479891e-5;inch=.0254
m,M=11262*gr,2439000*gr;d=8.85*inch;R=36.65*inch;g=9.812
F=G*M*m/d**2
print('small %.4f kg big %.2f kg; 12-in lead sphere %.1f kg, 8-in %.1f kg'%(m,M,math.pi/6*(12*inch)**3*11340,math.pi/6*(8*inch)**3*11340))
print('F=%.3g N = weight of %.1f ug, quartz grain %.3f mm (sphere)'%(F,F/g*1e9,(6*F/g/2650/math.pi)**(1/3)*1e3))
print('Earth/big = %.3g ; ratio dist %.3g ; mass %.3g ; on-screen product %.3g'%(m*g/F,6.371e6/d,M*m*g/F*(6.371e6/d)**2,158*47e6*28e6**2))
# torsion balance, own version: big ball offset perpendicular 8.85 in from ball mid position, rods same separation as balls -> big ball on circle R
def torque(th,ph):
    b=(R*math.cos(th),R*math.sin(th));T=0
    for s in(1,-1):
        w=(s*R*math.cos(ph),s*R*math.sin(ph));r=(w[0]-b[0],w[1]-b[1]);q=math.hypot(*r);f=G*M*m/q**3
        T+=b[0]*f*r[1]-b[1]*f*r[0]
    return 2*T
marm=398*gr
I=2*(m+marm)*R*R
for N in(423,425,895):
    k=I*(math.pi/N)**2; ph=math.asin(d/R);th=0
    for _ in range(50):th=torque(th,ph)/k
    print('swing %d s: shift %.2f marks one side, side to side %.2f marks = %.2f mm at the ruler'%(N,th*38.3*20,2*th*38.3*20,2*th*38.3*25.4))
obs=[6.18,5.92,5.9,5.98,6.1,5.72,6.15,6.09,6.12,5.97,6.1,5.78,5.64]
print('observed sample mean %.2f marks = %.2f mm'%(sum(obs)/len(obs),sum(obs)/len(obs)*1.27))
D=[5.5,5.61,4.88,5.07,5.26,5.55,5.36,5.29,5.58,5.65,5.57,5.53,5.62,5.29,5.44,5.34,5.79,5.1,5.27,5.39,5.42,5.47,5.63,5.34,5.46,5.3,5.75,5.68,5.85]
print('mean29 %.3f; first six %.3f; with 5.88 %.3f; last 23 %.3f; all with 5.88 %.3f'%(sum(D)/29,sum(D[:6])/6,(sum(D[:6])+1)/6,sum(D[6:])/23,(sum(D)+1)/29))
ex=[25.8,17.5,25.4,18.1,25.0]
a=[abs(ex[i]-ex[i+1]) for i in range(4)];print('decay per swing in his Sept 6 run',[round(a[i+1]/a[i],3) for i in range(3)])
print('today',5.9722e24/(4/3*math.pi*6.371e6**3)/1000,'5.45 off %.2f%%, 5.48 off %.2f%%'%((1-5.448/5.513)*100,(1-5.48/5.513)*100))
