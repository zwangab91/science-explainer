import numpy as np
def rim(t): # height of the rim; narration: 62.2 lower / 67.6 again / 68.9 and again
    k=[(0,9.),(62.2,9.),(65.0,3.6),(67.6,3.2),(68.7,1.5),(68.95,1.45),(70.2,.62),(71.,.55),(75.5,.21),(99,.21)]
    return np.interp(t,[a for a,_ in k],[b for _,b in k])
