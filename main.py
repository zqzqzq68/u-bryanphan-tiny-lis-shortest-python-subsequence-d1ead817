import os;from bisect import*
i,=os.listdir('/input')
a=[*map(int,open('/input/'+i).read().split())][1:]
o=''
while a:
 n=a.pop(0);s=[]
 for x in a[:n]:j=bisect_left(s,x);s[j:j+1]=[x]
 a=a[n:];o+='%d\n'%len(s)
open(f'/output/{i[:-3]}.out','w').write(o)
