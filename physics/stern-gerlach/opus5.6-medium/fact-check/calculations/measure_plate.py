# Gap between the two dark lines on the film's plate at 1:26.6.
# plate_profile.txt = brightness down the middle of the plate: a 120 x 700 pixel strip of the 1920 x 1080 frame,
# starting at x=900, y=200, averaged across to one column. The 0.2 mm scale bar in the frame is 169 pixels long.
d=[int(x) for x in open('plate_profile.txt')]
sm=[sum(d[max(0,i-6):i+7])/len(d[max(0,i-6):i+7]) for i in range(len(d))]
a=min(range(250,350),key=lambda i:sm[i]);b=min(range(360,460),key=lambda i:sm[i]);print('dark rows',200+a,200+b,'gap mm',(b-a)/169*.2)
