# Unpacks the web fonts (woff2) into ttf files, which the lettering code can read.
import root,glob
from fontTools.ttLib import TTFont
for f in glob.glob('fonts/*.woff2'): t=TTFont(f,recalcTimestamp=False);t.flavor=None;t.save(f[:-5]+'ttf')
