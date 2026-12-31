# REWRITTEN: this was worked out by hand during the check and written out as code afterwards.
# Final means of the noon and evening runs in the 1887 paper (in wavelengths), minus a straight-line drift.
# Run: python3 table_residuals.py
runs={'noon':[.784,.762,.755,.738,.721,.720,.715,.692,.661],
      'evening':[1.047,1.062,1.063,1.081,1.088,1.109,1.115,1.114,1.120]}
for name,v in runs.items():
    r=[x-(v[0]+(v[-1]-v[0])*i/8) for i,x in enumerate(v)]
    print(name,[round(x,4) for x in r],'largest',round(max(map(abs,r)),4))
