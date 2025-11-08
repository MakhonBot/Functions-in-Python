print("Activity 1")
print()

def greet():   
    n = input("Enter your name...") 
    print()
    print("Hey,", n, "! Good evening!")

greet()

print()
print()

print("Activity 2")
print()
m = int(input("Enter a number..."))
def abv():
    print()
    
    if m >= 0:
        return m
    else:
        return -m
        
print("Absolute value of", m, " is ", abv())

print()
print()

print("Activity 3")
print()

def pal(string):
    l = 0
    r = len(string) - 1

    while r >= l :
        if not string[l] == string[r]:
            return False
        l += 1
        r -= 1
    return True
print()
o = input("Check a palindrome..!")
print(pal(o))