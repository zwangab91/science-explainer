# Independent check of the letter-by-letter surprise shown in the film, written from the GPT-2 paper's architecture (not from the film's code).
# usage: python3 -I gpt2_letters.py <folder with gpt2-pytorch_model.bin, gpt2-vocab.json>
import sys,os,json,pickle,struct,collections,numpy as np
d=sys.argv[1]
class Safe(pickle.Unpickler):                       # reads tensors only, runs nothing from the file
    def persistent_load(self,p):return p[2],p[4]
    def find_class(self,m,n):
        if (m,n)==('collections','OrderedDict'):return collections.OrderedDict
        if n=='_rebuild_tensor_v2':return lambda st,off,size,stride,*r:(st[0],off,tuple(size),tuple(stride))
        if m=='torch' and n.endswith('Storage'):return n
        raise pickle.UnpicklingError(m+'.'+n)
f=open(os.path.join(d,'gpt2-pytorch_model.bin'),'rb')
for _ in range(3):Safe(f).load()
meta=Safe(f).load();keys=Safe(f).load();store={}
for k in keys:
    n,=struct.unpack('<q',f.read(8));store[k]=np.frombuffer(f.read(4*n),'<f4')
w={}
for name,(k,off,size,stride) in meta.items():
    n=int(np.prod(size));a=store[k][off:off+n]
    assert len(size)==1 or stride[-1]==1, name      # plain row order
    w[name.removeprefix('transformer.')]=a.reshape(size).astype(np.float64)
vocab=json.load(open(os.path.join(d,'gpt2-vocab.json')))
keep=[*range(33,127),*range(161,173),*range(174,256)];tab={};n=0
for b in range(256):
    if b in keep:tab[chr(b)]=b
    else:tab[chr(256+n)]=b;n+=1
tok=[b'']*len(vocab)
for s,i in vocab.items():tok[i]=b'\xff\xff' if s=='<|endoftext|>' else bytes(tab[c] for c in s)
ids={t:i for i,t in enumerate(tok)};EOT=vocab['<|endoftext|>']
def norm(x,p):
    u=x-x.mean(1,keepdims=True);return u/np.sqrt((u*u).mean(1,keepdims=True)+1e-5)*w[p+'.weight']+w[p+'.bias']
def soft(a):
    e=np.exp(a-a.max(-1,keepdims=True));return e/e.sum(-1,keepdims=True)
memo={}
def nxt(seq):                                       # chance of every possible next token
    seq=tuple(seq)
    if seq in memo:return memo[seq]
    T=len(seq);x=w['wte.weight'][list(seq)]+w['wpe.weight'][:T];block=np.triu(np.full((T,T),-np.inf),1)
    for l in range(12):
        p=f'h.{l}.';h=norm(x,p+'ln_1')@w[p+'attn.c_attn.weight']+w[p+'attn.c_attn.bias']
        out=np.zeros_like(x)
        for j in range(12):
            q,k,v=(h[:,768*i+64*j:768*i+64*j+64] for i in range(3));out[:,64*j:64*j+64]=soft(q@k.T/8+block)@v
        x=x+out@w[p+'attn.c_proj.weight']+w[p+'attn.c_proj.bias']
        h=norm(x,p+'ln_2')@w[p+'mlp.c_fc.weight']+w[p+'mlp.c_fc.bias']
        h=.5*h*(1+np.tanh(np.sqrt(2/np.pi)*(h+.044715*h**3)));x=x+h@w[p+'mlp.c_proj.weight']+w[p+'mlp.c_proj.bias']
    memo[seq]=soft(norm(x,'ln_f')[-1]@w['wte.weight'].T);return memo[seq]
def starts(seq,s,depth=2):                          # chance that the text goes on with the bytes s, over the ways of cutting s into tokens
    p=nxt(seq);t=sum(p[i] for i,b in enumerate(tok) if b.startswith(s))
    if depth>0:
        for n in range(1,len(s)):
            i=ids.get(s[:n])
            if i is not None and p[i]>1e-7:t+=p[i]*starts(seq+[i],s[n:],depth-1)
    return t
text='The cat sat on the moon';words=['The',' cat',' sat',' on',' the',' moon'];out=[];ctx=[EOT];tot=0
print('likeliest next words after "The cat sat on the":',[(tok[i].decode(),round(float(nxt([EOT]+[ids[x.encode()] for x in words[:5]])[i]),3)) for i in np.argsort(-nxt([EOT]+[ids[x.encode()] for x in words[:5]]))[:8]])
for wd in words:
    b=wd.encode();last=1.
    if b[:1]==b' ':                                  # the space also says that the word before has ended
        c=starts(ctx,b' ');prev=ctx[:-1];last=starts(prev,tok[ctx[-1]]);out.append((' ',-np.log2(nxt(prev)[ctx[-1]]*c/last)));last=c;r=range(2,len(b)+1)
    else:r=range(1,len(b)+1)
    for n in r:
        q=starts(ctx,b[:n]);out.append((chr(b[n-1]),-np.log2(q/last)));last=q
    tot-=np.log2(nxt(ctx)[ids[b]]);ctx.append(ids[b])
shown=[3.61,.513,.365,.247,4.55,2.9,3.986,2.382,3.959,2.869,2.506,.037,1.985,.143,.01,1.108,.118,.013,.015,5.733,2.301,2.173,.007]
print('letter  mine  film');[print(f'  {c!r}  {x:5.2f}  {y:5.2f}') for (c,x),y in zip(out,shown)]
print('total mine %.1f bits, film 41.5; whole words as tokens %.1f bits; per letter %.2f'%(sum(x for _,x in out),tot,sum(x for _,x in out)/23))
the=[EOT]+[ids[x.encode()] for x in words[:5]];m=starts(the,b' m')
print('after "The cat sat on the m":',{c:round(float(100*starts(the,b' m'+c.encode())/m),1) for c in 'aeiouy'},'per cent')
