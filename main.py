from os import*
from re import*
del open
i,o=[getenv('MAKEFUN_%s_DIR'%x,'/'+x.lower())for x in('INPUT','OUTPUT')]
f,=listdir(i)
open(o+'/'+f[:-2]+'out','w').write(str(sum(map(int,findall(r'took=(\d{1,30})ms',open(i+'/'+f).read())))))
