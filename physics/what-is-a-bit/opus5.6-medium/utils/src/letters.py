# bits of surprise of every letter in the sentence, and a random string of the same length
import sys,json,os,random;sys.path.insert(0,os.path.abspath('sim'));os.chdir('sim');import gpt2;os.chdir('..')
s='The cat sat on the moon';r=gpt2.letters(s);b=[round(x,3) for _,x in r]
ix=gpt2.pre(b'The cat sat on the');p=gpt2.probs(ix);m=lambda q:sum(p[j] for j,t in enumerate(gpt2.TOK) if t.startswith(q))
R=random.Random(3);z=''.join(R.choice('abcdefghijklmnopqrstuvwxyz ') for _ in s)
json.dump(dict(text=s,bits=b,total=round(sum(b),2),mean=round(sum(b)/len(b),3),random=z,after_m={c:round(float(m(b' m'+c.encode())/m(b' m')),4) for c in 'abcdefghijklmnopqrstuvwxyz'}),open('weblet/letters.json','w'));print(open('weblet/letters.json').read())
