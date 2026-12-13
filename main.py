import os;i,o=os.getenv('MAKEFUN_INPUT_DIR','/input'),os.getenv('MAKEFUN_OUTPUT_DIR','/output');f,=os.listdir(i);a=open(i+'/'+f).read().split();j=1;o=open(o+'/'+f[:-2]+'out','w')
while a[j:]:
 R,C=map(int,a[j:j+2]);w=C+1;g='#'*w+'#'.join(a[j+2:j+R+2])+'#'*w;j+=R+2;d={g.index('S'):0};q=[*d]
 for p in q:
  for n in p+1,p-1,p+w,p-w:
   if g[n]>'#'and n not in d:d[n]=d[p]+1;q+=n,
 print(d.get(g.index('E'),-1),file=o)
