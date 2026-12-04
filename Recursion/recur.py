'''def greet():
    print("Good")
    return
#this is said to be head recursion 
greet() 
greet()
greet()'''

#this is said to be tail recursion
count = 0
def greet2():
    global count
    if count == 4:
        return
    count += 1
    greet2()
    print("Good Morning")

greet2()

'''
TC = O(n+1) == O(n)
SC = O(n+1) == O(n)
'''