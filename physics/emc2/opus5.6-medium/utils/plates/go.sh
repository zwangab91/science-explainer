python3 clip.py spp=48 out=pl/clip
python3 tea.py spp=48 ang=6 shot=close out=pl/close
A=$(python3 -c "print(','.join('%.3f'%(i*.165) for i in range(41)))")
python3 tea.py spp=20 ang=$A shot=wide out=pl/wide one=1 
echo ALLDONE
