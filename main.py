import re,glob
n,=glob.glob("/input/*");q=open("/output/"+n[7:-2]+"out",'w')
for b in re.findall(r'\n\D+',open(n).read()):
 w=b.find('\n',1);m=sum((c>'#')<<i for i,c in enumerate(b));d=0;u=1<<b.find('S')
 while u and m>>b.find('E')&1:d+=1;m-=(u:=(u<<1|u>>1|u<<w|u>>w)&m)
 print(u and d or-1,file=q)