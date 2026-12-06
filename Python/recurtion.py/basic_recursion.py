# ** BASIC RECURSION PROBLEM 



#* Q1 PRINT NAME N TIMES

# def Name(i,n):
#   if i>n:
#       return 
#   print(name)
#   Name(i+1,n)
# name=str(input("Enter your name:"))
# n=int(input("number of times you want to print your name :"))
# Name(0,n)




# **PRINT LINEARLY FROM 1 TO N
# def Printone_n(i,n):
#    if n<i:
#       return 
#    print(i)
#    Printone_n(i+1,n)
# n=int(input("Enter what you want :"))
# Printone_n(1,n)

   
# PRINT FROM N TO 1 
# def Printone_n(i,n):
#    if i<1:
#       return 
#    print(i)
#    Printone_n(i-1,n)
# n=int(input("Enter what you want :"))
# Printone_n(n,n)


# PRINT LINEARLY FROM 1 TO N(BUT BACKTRACK )

# **PRINT FROM N TO 1 (recursion and BACKTRACK)

def Print_n_o(i,n):
  if(i>n):
    return 
  Print_n_o(i+1,n)
  print(i)
n=int(input("Enter a number :"))
Print_n_o(1,n)
