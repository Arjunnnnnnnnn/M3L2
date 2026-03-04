def cube(a):
    return a**3
def div(a):
    if a%3==0:  
        return cube(a) 
        
    else:
        return("Not divisible by 3.")
a=int(input("Enter a number: "))
print("Cube of number is:", div(a)) 