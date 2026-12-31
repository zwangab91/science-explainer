import pickle,sys
class U(pickle.Unpickler):
    def find_class(s,m,n): raise pickle.UnpicklingError(m+'.'+n)
for f in('diag4','diag5'):
    d=U(open(f'{sys.argv[1]}/{f}.pkl','rb')).load()  # folder: app/cache in the film's source archive
    print(f,type(d),len(d)); 
    it=d.items() if isinstance(d,dict) else enumerate(d)
    for k,v in list(it)[:12]:
        try: print(k,len(v),len(set(map(repr,v))),repr(v[0])[:160] if len(v) else '')
        except TypeError: print(k,repr(v)[:200])
