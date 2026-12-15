## read a percentage value based on that print results 
# per 85 to 100 is distinction
# per 60 to 84 is first class
# per 50 to 59 is second class
# per 35 to 49 is pass
# per<35 is fail

print ( " MARKS LIST " ) 
eng = int ( input ( " ENGLISH " ) )
print ( " english " , eng ) 
tam = int ( input ( " TAMIL " ) )
print ( " tamil " , tam ) 
mat = int ( input ( " MATHS " ) )
print ( " maths " , mat ) 
sci = int ( input ( " SCIENCE " ) )
print ( " science " , sci ) 
soc = int ( input ( " SOCIAL SCIENCE " ) )
print ( " socialscience " , soc ) 
TOT = eng + tam + mat + sci + soc 
print ( " total marks = " , TOT ) 

per = int ( TOT / 5 ) 
print ( " percentage = " , per ) 


if(per<0 or per>100):
    print("invalid input")
elif(per>=85 and per<=100):
    print(" distinction")
elif(per>=60 and per<=84):
    print(" first class")
elif(per>=50 and per<=59):
    print(" second class")
elif(per>=35 and per<=49):
    print(" pass")
else:
    print("fail")
    

print ( " ALL THE BEST " ) 
