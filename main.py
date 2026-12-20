O=open
from os import*
from re import*
g=getenv
d=g('MAKEFUN_INPUT_DIR','/input')
f=listdir(d)[0]
O(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(str(sum(map(int,findall(r'took=(\d+)ms',O(d+'/'+f).read())))))
