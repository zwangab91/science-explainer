import json,re
from kokoro_onnx.tokenizer import Tokenizer
TK=Tokenizer()
for i,g,s in json.load(open('script.json')):
    for x in re.split(r'(?<=[.?:])\s+',s):print(i,x,'|',TK.phonemize(x,'en-us'))
