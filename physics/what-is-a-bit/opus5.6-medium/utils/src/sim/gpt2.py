# GPT-2 (124M) in plain numpy: how surprising is each next letter?
import pickle,io,json,numpy as np,struct,sys
class U(pickle.Unpickler):
    def persistent_load(s,p):return p
    def find_class(s,m,n):
        if n=='_rebuild_tensor_v2':return lambda st,off,size,stride,*a:(st[2],off,size,stride,st[1])
        if 'Storage' in n:return n
        import collections
        if n=='OrderedDict':return collections.OrderedDict
        raise Exception(m+n)
f=open('gpt2-pytorch_model.bin','rb');pk=lambda:U(f).load()
pk();pk();pk();D=pk();ks=pk();ST={}
for k in ks:n=struct.unpack('<q',f.read(8))[0];ST[k]=np.frombuffer(f.read(4*n),np.float32)
def T(v):k,o,s,st,_=v;return np.lib.stride_tricks.as_strided(ST[k][o:],s,[4*x for x in st]).copy()
W={k.replace('transformer.',''):T(v) for k,v in D.items()}
V=json.load(open('gpt2-vocab.json'))
bs=list(range(33,127))+list(range(161,173))+list(range(174,256));cs=bs[:];n=0
for b in range(256):
    if b not in bs:bs.append(b);cs.append(256+n);n+=1
dec={chr(c):b for b,c in zip(bs,cs)};TOK=[None]*len(V)
for k,i in V.items():TOK[i]=bytes(dec.get(c,63) for c in k) if k!='<|endoftext|>' else b'\xff'
IDX={t:i for i,t in enumerate(TOK)}
gelu=lambda x:.5*x*(1+np.tanh(np.sqrt(2/np.pi)*(x+.044715*x**3)))
def ln(x,p):m=x.mean(-1,keepdims=True);s=x.var(-1,keepdims=True);return (x-m)/np.sqrt(s+1e-5)*W[p+'.weight']+W[p+'.bias']
def sm(x):x=x-x.max(-1,keepdims=True);e=np.exp(x);return e/e.sum(-1,keepdims=True)
def probs(ids):
    n=len(ids);x=W['wte.weight'][ids]+W['wpe.weight'][:n];M=np.tril(np.ones((n,n)))==0
    for i in range(12):
        h=f'h.{i}.';y=ln(x,h+'ln_1')@W[h+'attn.c_attn.weight']+W[h+'attn.c_attn.bias'];q,k,v=[a.reshape(n,12,64).transpose(1,0,2) for a in np.split(y,3,-1)]
        a=q@k.transpose(0,2,1)/8;a[:,M]=-1e9;y=(sm(a)@v).transpose(1,0,2).reshape(n,768);x=x+y@W[h+'attn.c_proj.weight']+W[h+'attn.c_proj.bias']
        y=gelu(ln(x,h+'ln_2')@W[h+'mlp.c_fc.weight']+W[h+'mlp.c_fc.bias']);x=x+y@W[h+'mlp.c_proj.weight']+W[h+'mlp.c_proj.bias']
    return sm((ln(x,'ln_f')[-1]@W['wte.weight'].T).astype(np.float64))
def pre(b):   # words -> one token each (checked)
    out=[50256];w=b.replace(b' ',b'\0 ').split(b'\0')
    for x in w:
        if x:out.append(IDX[x])
    return out
def letters(text):
    """bits of surprise of every character, by adding up all vocabulary tokens that begin with what is known of the current word"""
    b=text.encode();out=[]
    for i in range(len(b)):
        k=b.rfind(b' ',0,i+1) if b[i:i+1]!=b' ' else i
        if k<0:k=0
        ctx=pre(b[:k]);p=probs(ctx);known=b[k:i];nx=b[k:i+1]
        a=sum(p[j] for j,t in enumerate(TOK) if t.startswith(nx));q=sum(p[j] for j,t in enumerate(TOK) if t.startswith(known)) if known else 1
        # the word could already be complete: count that too when we are inside it
        if b[i:i+1]==b' ' and i:
            k=b.rfind(b' ',0,i);k=max(k,0);w=b[k:i];p=probs(pre(b[:k]));q=sum(p[j] for j,t in enumerate(TOK) if t.startswith(w));e=IDX[w];p2=probs(pre(b[:i]));a=p[e]*sum(p2[j] for j,t in enumerate(TOK) if t.startswith(b' '))
        out.append((text[i],float(-np.log2(a/q))));
    return out
if __name__=='__main__':
    for t in sys.argv[1:]:
        r=letters(t);print(t,'total',round(sum(x for _,x in r),1),'mean',round(np.mean([x for _,x in r]),2));print(' '.join(f'{c}{x:.1f}' for c,x in r))
        k=t.rfind(' ');p=probs(pre(t[:k].encode()));o=np.argsort(-p)[:12];print([(TOK[j].decode(),round(p[j],3)) for j in o])
        m=sum(p[j] for j,x in enumerate(TOK) if x.startswith(b' m'));print({c:round(sum(p[j] for j,x in enumerate(TOK) if x.startswith(b' m'+c.encode()))/m,3) for c in 'aoieuy'})
