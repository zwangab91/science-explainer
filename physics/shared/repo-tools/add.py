# usage: add.py spec.json   spec: folder,thread,thread_id,title,cost,group_after,t,topic (middle of the coordinator's note), replies[[id,t,text]], fixes[[t,text]]
import json,sys
S=json.load(open(sys.argv[1])); W='/tmp/w/'
sys.path.insert(0,W); from notes import N
if S['folder'] in N: S['thread'],S['note']=N[S['folder']]
C=['MESSAGE_ID'+x for x in('8qRPMa72Je2Ws7xwVDNWDE','HeAJJtJa8NkkHtAB8D6eFU','Ctzw1YVqLZ1TYindXo6KU9','RPoYUjA89M4Nu4Q8LsDUYs')]
d=json.load(open(W+'th.json')); k=S['thread_id']
d['th'][k]=dict(title=S['thread'],t=S['t'],ctx=C,note=S['note'])
d['rep'][k]={i:[t,x] for i,t,x in S['replies']}; json.dump(d,open(W+'th.json','w'))
p=json.load(open(W+'prompts.json')); p['out']=[o for o in p['out'] if not(o[1]=='message_thread' and o[2]['thread_id']==k)]
for t,x in S.get('fixes',[]): p['out'].append([t,'message_thread',dict(thread_id=k,text=x,context_message_ids=['MESSAGE_ID']),''])
json.dump(p,open(W+'prompts.json','w'))
m=open(W+'meta.py').read(); f=S['folder']
if f"'{f}':" not in m: open(W+'meta.py','w').write(m.replace('}\nHOLD',f"{f!r}:({S['thread']!r},{S['title']!r},{S['cost']}),\n}}\nHOLD"))
t=open(W+'tools/top.py').read()
if f"'{f}'" not in t: a=S['group_after']; assert t.count(f"'{a}'")==1; open(W+'tools/top.py','w').write(t.replace(f"'{a}'",f"'{a}','{f}'"))
