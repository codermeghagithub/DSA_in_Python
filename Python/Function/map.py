# ** map(function,collection)=>APPLIES A GIVEN FUNCTION TO ALL ITEMS IN A COLLECTION 

def c_to_f(temp):
  return (temp* 9/5)+32
cel_temp=[0.0,10.0,30.0,23.9,99.00]
ferenhite_temp=map(c_to_f,cel_temp)


for i in cel_temp:
  f=(i*9/5)+32 
  print(f)  
# c_to_f(ferenhite_temp)  #** IF WE USE MAP DO NOT NEED FUNCTION CALL MANUALLY the function for every element. map() calls the function automatically for each element in the iterable.


print(ferenhite_temp)

for f in ferenhite_temp:
  print(f)


# INSTEAD OF MAP USE FORLOOP 

def c_to_f(temp):
    return (temp * 9/5) + 32

cel_temp = [0.0, 10.0, 30.0, 23.9, 99.00]

fahrenheit_temp = map(c_to_f, cel_temp)

for f in fahrenheit_temp:
    print(f)