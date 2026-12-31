# Rough estimate: extra air pushed aside when a 350 ml glass jar warms by 75 degrees C, in milligrams.
# Two values bracket the expansion of borosilicate and ordinary glass. Run: python3 buoyancy.py
print('glass 3.3e-6..9e-6 lin:',[350e-6*3*a*75*1.2*1e6 for a in(3.3e-6,9e-6)],'mg')
