import re,json
t=open(__import__('sys').argv[1]).read()
out=[]
for k in range(31,94):
    m=re.search(r"'k%dr': \{(.*?)\}"%k,t,re.S).group(1)
    out.append((k,re.search(r"'author': (.*?),\n",m).group(1).strip("'\""),re.search(r"'original_rank': (\w+)",m).group(1)))
json.dump(out,open('names.json','w'))
