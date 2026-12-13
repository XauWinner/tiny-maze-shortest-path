import glob,re
f,=glob.glob('/input/*');o=open('/output/'+f[7:-2]+'out','w')
for z in re.findall(r'\n\D+',open(f).read()):
 k=z.index('\n',1);a=sum((c>'#')<<i for i,c in enumerate(z));s=1<<z.index('S');d=0
 while s and a>>z.index('E')&1:d+=1;a-=(s:=(s*2|s>>1|s<<k|s>>k)&a)
 print(s and d or-1,file=o)