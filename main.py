# LIS length per case: patience sorting with bisect (strictly increasing).
import os,bisect as b
i=os.listdir('/input')[0]
t=open('/input/'+i,'rb').read().split()
p=1;o=[]
for _ in range(int(t[0])):
 n=int(t[p]);p+=1;a=[]
 for x in map(int,t[p:p+n]):
  j=b.bisect_left(a,x)
  if j==len(a):a.append(x)
  else:a[j]=x
 p+=n;o.append(str(len(a)))
os.makedirs('/output',exist_ok=True)
open('/output/'+os.path.splitext(i)[0]+'.out','w').write('\n'.join(o)+'\n')
