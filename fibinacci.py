
def fibonacci(n):
    
    #Best case: when n==0 or n==1
    if n<=1:
        return n
    #Recursive case: when n>1
    else:
        return fibonacci(n-1) + fibonacci(n-2)
        
    
number=10
print(f"The fibonacci series till {number} is: ")
for i in range(number):
    print(fibonacci(i) , end=" ")