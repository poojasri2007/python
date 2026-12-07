def strlen(str):
    c = 0
    while str[c:]:
        c += 1
    return c
def strrev(str):
    rstr = ""
    l = strlen(str)
    while l>0:
        rstr = rstr + str[l-1]
        l = l-1
    return rstr
def strcat(str1,str2):
    return (str1+str2)
def strcmp(str1,str2):
    if str1 == str2:
        print("The given strings are same")
    else:
        print("The given strings are not same")

print("1. String Length\n2. String Reverse\n3. String Cancatenation\n4. String Comparison")

while (1):
    n = int(input("Enter your choice:"))
    if n == 1:
        str = input("Enter a String: ")
        print("String Length: ",strlen(str))
    elif n==2:
        str = input("Enter a String: ")
        print("String Reverse: ",strrev(str))
    elif n==3:
        str1 = input("Enter the first String: ")
        str2 = input("Enter the second String: ")
        print("String Concatenation: ",strcat(str1,str2))
    elif n==4:
        str1 = input("Enter the first String: ")
        str2 = input("Enter the second String: ")
        print("String Comparison: ",strcmp(str1,str2))
    elif n==5:
        print("Existing")
    else:
        print("Invalid choice")
