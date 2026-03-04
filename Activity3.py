def fact(a,f=1):
    '''This is a funtion for factorial'''
    for i in range(1,a+1):
        f*=i
    return f

a=int(input("Enter a number: "))
print(fact.__doc__)
print(fact(a))