def func(i, n):
    if i > n:
        return
    print(i)
    func(i+1, n)

func(1,6)
# the above function prints the values in the form of 1,2,3,4,5,6
# this is known as parametric recursion

def func2(i,n):
    if i == n:
        return
    func2(i+1, n) #this prints in backtrack format said to tail recursion 
    print(i)
func2(1,6)

