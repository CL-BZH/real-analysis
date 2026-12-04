r"""Replace \cref{book-...} in solution files by explicit names (cleveref does not
see the labels imported by xr-hyper)."""
import re,sys
names={'thm':'Theorem','prop':'Proposition','lem':'Lemma','cor':'Corollary','def':'Definition',
       'ex':'Example','exr':'Exercise','sec':'Section','fig':'Figure','eq':'equation'}
for p in sys.argv[1:]:
    s=open(p).read()
    def r(m):
        kind=m.group(1).split(':')[1]
        return names[kind]+'~\\ref*{book-'+m.group(1)+'}'
    s=re.sub(r'\\cref\{book-([a-z-]+:[a-z]+:[A-Za-z0-9-]+)\}',r,s)
    open(p,'w').write(s)
