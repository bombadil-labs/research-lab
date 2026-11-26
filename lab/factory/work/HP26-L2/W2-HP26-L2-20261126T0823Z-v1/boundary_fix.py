# Correct the auxiliary negative-index lookup in projection.py (mpmath matrix[-1] is not the last row).
import mpmath as m, time, json
from pathlib import Path
out=[]
for dps in (80,160):
 m.mp.dps=dps;start=time.monotonic();g=18*m.pi
 def a(j):return m.mpf(j+1)/m.sqrt((2*j+1)*(2*j+3))
 for n in (32,64):
  F=m.matrix(n)
  for i in range(n):
   j=2*i;F[i,i]=j*(j+1)+g*g*(a(j)**2+(a(j-1)**2 if j else 0))
   if i+1<n:F[i,i+1]=F[i+1,i]=g*g*a(j)*a(j+1)
  E,U=m.eigsy(F);out.append({'dps':dps,'n':n,'eigenvalues':[str(E[i]) for i in (0,1,2)],'omitted_next_row_residual':[str(g*g*a(2*n-2)*a(2*n-1)*abs(U[n-1,i])) for i in (0,2)],'elapsed_since_precision_start':time.monotonic()-start})
Path(__file__).with_name('boundary-fix.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
