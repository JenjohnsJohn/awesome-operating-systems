def schedule(jobs,quantum):
 if quantum<=0:raise ValueError("quantum")
 q=[[n,t] for n,t in jobs];out=[]
 while q:
  n,t=q.pop(0);used=min(t,quantum);out.append((n,used));t-=used
  if t:q.append([n,t])
 return out
