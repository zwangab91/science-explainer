# every number said or shown, from Cavendish's published sizes
import numpy as np
G=6.6743e-11;g=9.82;gr=6.479891e-5;inch=.0254
m,M,d=11262*gr,2439000*gr,8.85*inch
a=G*M/d**2;print('small ball %.4f kg, big ball %.2f kg, distance %.4f m'%(m,M,d));print('pull %.3g N = weight of %.1f micrograms'%(a*m,a*m/g*1e9))
print('quartz grain of that weight: %.3f mm across'%((6*a*m/g/2650/np.pi)**(1/3)*1e3));print('Earth pull / big ball pull: %.3g'%(g/a))
r=6.371e6/d;print('distance ratio %.3g'%r,' product %.4g kg'%(M*g/a*r*r),' from the rounded numbers on screen %.3g kg'%(158*47e6*28e6**2))
print('with his own density 5.448: Earth %.3g kg, pull ratio %.3g'%(5.972e24*5.448/5.513,g/a*5.448/5.513))
print('sand, 0.73 kg at 1600 kg/m3: %.2f litres; mug in film %.2f'%(m/1.6,np.pi*.4**2*.85))
for N,obs in((895,'14.1 to 14.3'),(423,'3.1')):print('one swing %d s: rest point moves %.2f scale marks; Cavendish saw %s'%(N,a*(N/np.pi)**2/(36.65*inch)*38.3/ .05*1.0,obs))
D=[5.5,5.61,4.88,5.07,5.26,5.55,5.36,5.29,5.58,5.65,5.57,5.53,5.62,5.29,5.44,5.34,5.79,5.1,5.27,5.39,5.42,5.47,5.63,5.34,5.46,5.3,5.75,5.68,5.85];print(len(D),'results, mean %.3f, against 5.513: %.1f%%; printed 5.48: %.1f%%'%(np.mean(D),100*(1-np.mean(D)/5.513),100*(1-5.48/5.513)))
