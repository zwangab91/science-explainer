# draws single frames and compares each with the same frame of a finished film: check_frames.py film.mp4 frame frame ...
import sys,subprocess,re
import film;from eng import read,W,H
for n in map(int,sys.argv[2:]):
    if n: film.frame((n-1)/30)
    film.frame(n/30);raw=read().tobytes()
    ff=['ffmpeg','-hide_banner','-nostats','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-ss',f'{max(0,(n-.5)/30):.4f}','-i',sys.argv[1],'-filter_complex','[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setpts=0,split[a][b];[1:v]trim=end_frame=1,setpts=0,split[c][d];[a][c]ssim;[b][d]psnr','-frames:v','1','-f','null','-']
    r=subprocess.run(ff,input=raw,capture_output=True).stderr.decode()
    print(f'frame {n}  {n/30:.2f} s  SSIM {re.search(r"All:([0-9.]+)",r)[1]}  PSNR {re.search(r"average:([0-9.inf]+)",r)[1]} dB',flush=True)
