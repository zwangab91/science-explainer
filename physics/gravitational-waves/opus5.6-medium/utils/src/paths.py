# every folder, worked out from where this file is
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
WORK=ROOT+'work/'; os.makedirs(WORK,exist_ok=True)      # rendered pieces and other results
