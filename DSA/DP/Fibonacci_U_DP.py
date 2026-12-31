def f_fib_u_DP(n):
  F=[0]*(n+1)
  F[0]=0 

  if n>=1:
    F[1]=1

  for i in range(2,n+1):
    F[i]=F[i-1]+F[i-2] 
    # print(F[i])

  return F[n]

print(f_fib_u_DP(6))   