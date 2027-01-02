"""Twin Paradox, the first 11:44 cut: speed of the light on screen, in pixels a second at 1920 wide.
Run: python3 light_speed_first_version.py FILM.mp4 (needs numpy and ffmpeg)."""
import sys,light_tracker
from light_tracker import go
light_tracker.FILM=sys.argv[1]
# each box and time window holds one straight stretch of light, without a turn
R=lambda a,b:print('   ratio %.3f'%(b/a))
R(go('5 v 3 Ben clock',117.3,12,(290,470,80,210)),go('5 v 3 Ada clock',116.3,24,(650,470,600,210)))
R(go('race on her ship',204.5,34,(920,310,80,200)),go('race for Ben',222.6,48,(230,318,420,204)))
R(go('steps on her ship',170.0,40,(240,420,120,370)),go('steps for Ben',127.9,70,(690,400,540,390)))
go('Ben map flash left',535.3,45,(700,400,260,60));go('Ben map flash right',535.3,45,(960,400,260,60))
go('Ada map flash left',555.0,120,(500,400,760,60));go('home map flash right',608.5,90,(330,400,1100,60))
