"""Twin Paradox, the corrected 11:44 cut: the flash on Ada's map of the way home (10:08.2 to 10:09.8), against the scale of that map.
Written when these scripts were saved: in light_speed_first_version.py the last window runs past 10:10.5, where the picture
starts to follow the clocks, so its number (159.5) is not a speed of light.
Run: python3 light_speed_way_home.py FILM.mp4 cues.json (needs numpy and ffmpeg)."""
import sys,json,light_tracker
from light_tracker import go
light_tracker.FILM=sys.argv[1];M=json.load(open(sys.argv[2]))['marks']
v=go('home map flash right',608.2,48,(640,400,460,60))
a,b=M['i_in']-.1,M['i_star']+1.5            # the flash starts; it reaches the star's clock, 6 years later on this map
print('scale of the map: 200 pixels a light-year, 6 years in %.3f s, so light should move %.1f; ratio %.3f'%(b-a,1200/(b-a),v*(b-a)/1200))
