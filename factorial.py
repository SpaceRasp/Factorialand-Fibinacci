#Factorial of a number
# 5! = 5 x 4 x 3 x 2 x 1

def factorial(n):
    
    if n==0 or n==1:
        return 1
    else:
        #Recursive case : n * factorial of (n-1)
        return n * factorial(n-1)
        

number = 5
print(f"The factorial of {number} is {factorial(number)}")

#Best case: when n=0 or 1
#REcursive case/ Worst case" when n>1 because it has to call the 
#function again and again taking longer time.

#time and Space Cimplexity: O(n)  Linear