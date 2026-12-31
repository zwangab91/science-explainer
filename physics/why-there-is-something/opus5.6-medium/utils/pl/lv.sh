python3 box.py o/b_full.exr 1 base 1920 1080 64 4
python3 box.py o/b_00.exr 0 base 1920 1080 48 4
for i in 12 1 2 3 4 5 6 7 8 9 10 11 13 14 15 16 17 18 19 20 21 22 23; do l=$(python3 -c "print(round($i/24,4))"); n=$(printf %02d $i); python3 box.py o/b_$n.exr $l base 1280 720 24 4; python3 box.py o/f_$n.exr $l flash 960 540 20 4; done
python3 box.py o/f_00.exr 0 flash 960 540 24 4; python3 box.py o/f_24.exr 1 flash 960 540 24 4
python3 bal.py 1280 720 40 4 0 24 24
python3 field.py o/field.exr 1920 1080 64 4
python3 grains.py o/grains.exr 2400 1350 110 4 x
python3 person.py o/person.exr 1920 1080 64 4
echo ALLDONE
