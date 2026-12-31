import math
D=math.pi/180
def prec(ra,dec,yr=1919.41):
    T=(yr-2000)/100
    z1=(2306.2181*T+0.30188*T*T)/3600*D; z2=(2306.2181*T+1.09468*T*T)/3600*D; th=(2004.3109*T-0.42665*T*T)/3600*D
    A=math.cos(dec)*math.sin(ra+z1);B=math.cos(th)*math.cos(dec)*math.cos(ra+z1)-math.sin(th)*math.sin(dec)
    return math.atan2(A,B)+z2,math.asin(math.sin(th)*math.cos(dec)*math.cos(ra+z1)+math.cos(th)*math.sin(dec))
S={'Aldebaran':(68.980,16.509),'Betelgeuse':(88.793,7.407),'Rigel':(78.634,-8.202),'Bellatrix':(81.283,6.350),'Pleiades':(56.75,24.12)}
def site(name,lat,lon,ut,sra,sdec):
    sra,sdec=prec(sra,sdec)
    J=2422107.5+ut/24;g=(280.46061837+360.98564736629*(J-2451545))%360
    print(name,'Sun of date RA %.3fh dec %.2f'%(sra/D/15%24,sdec/D))
    def hz(ra,dec):
        H=(g+lon)*D-ra;l=lat*D
        return -math.cos(dec)*math.sin(H),math.sin(dec)*math.cos(l)-math.cos(dec)*math.cos(H)*math.sin(l),math.sin(dec)*math.sin(l)+math.cos(dec)*math.cos(H)*math.cos(l)
    s=hz(sra,sdec);alt=math.asin(s[2]);az=math.atan2(s[0],s[1])
    R=(math.cos(az),-math.sin(az),0);U=(-math.sin(alt)*math.sin(az),-math.sin(alt)*math.cos(az),math.cos(alt))
    print('  Sun alt %.1f az %.1f'%(alt/D,az/D%360))
    for k,(r,d) in S.items():
        ra,dec=prec(r*D,d*D);v=hz(ra,dec);dot=lambda a,b:sum(x*y for x,y in zip(a,b))
        x,y,w=dot(v,R),dot(v,U),dot(v,s)
        nx=-math.cos(dec)*math.sin(ra-sra);ny=math.sin(dec)*math.cos(sdec)-math.cos(dec)*math.sin(sdec)*math.cos(ra-sra)
        print('  %-10s alt diff %+5.1f az %5.1f | on screen from Sun: right %+5.1f up %+5.1f deg | north-up: right %+5.1f up %+5.1f | turn %.0f anticlockwise'%(k,math.asin(v[2])/D-alt/D,math.atan2(v[0],v[1])/D%360,math.degrees(x),math.degrees(y),math.degrees(nx),math.degrees(ny),(math.atan2(y,x)-math.atan2(ny,nx))/D%360))
site('Sobral',-3.69,-40.35,12+1/60,4.4287443638*15*D,21.68198*D)
site('Principe',1.67,7.45,14+14/60,4.435065590659*15*D,21.69615*D)
