export OMP_NUM_THREADS=4
python3 tea.py res=1080 spp=36 th=4 out=f/t pass=lamp,tea,cup,spoon,table,person,room,therm
python3 iron.py res=1080 spp=32 th=4 out=f/i
python3 kiln.py res=1080 spp=48 th=4 out=f/k pass=lamp,walls,white,black,shiny,clay,blue
echo ALLDONE
