#palindrome
'''def palindrome(num):
    return num==num[::-1]
num=input("Enter a number or string:")
print(palindrome(num))
'''
#palindrome without slicing
'''
def is_palindrome(s):
    n=len(s)
    left=0
    right=n-1
    while left<right:
        if s[left]!=s[right]:
            return f"{s} is not a Palindrome"
        left+=1
        right-=1
    return f"{s} is Palindrome"
s=input("Enter a number or string:")
print(is_palindrome(s))
'''
#factorial
'''
def factorial(n):
    if n==1 or n==0:
        return 1
    return n*factorial(n-1)
n=int(input("Enter a number:"))
print(factorial(n))
'''

#fibonacii
'''
def fibonacii(num):
    if num<=1:
        return num
    else:
        return fibonacii(num-1)+fibonacii(num-2)
num=int(input("Enter a number:"))
for i in range(num):
    print(fibonacii(i),end=" ")
'''

#Reverse string 
'''
def reverse_string(str):
    return str[::-1]
str=input()
print(reverse_string(str))
'''

#Reverse string without slicing
'''
def reverse_string(str):
    rev=" "
    for char in str:
        rev=char+rev
    return f"{rev} is reversed string of {str}"

str=input("Enter a string to reverse:")
print(reverse_string(str))
'''

#Maximum in an array
'''
def max_in_array(arr):
    max=arr[0]
    index=0
    for i in range(1,len(arr)):
        if arr[i]>max:
            max=arr[i]
            index=i       
    print("At",index,"maximum value found")
            
    return f"value {max}"
n=int(input("Enter a number:"))
for i in range(n):
    arr=list(map(int,input("Enter values of array:").split()))
    if len(arr)>1:
        print(max_in_array(arr))
    else:
        print("Array should contain more than one element")
    break
#arr=[3,10,45,3,5]
#print(max_in_array(arr))
'''

#Number of charaters in a string/sentence
'''
def freq_char(str):
    str=str.replace(" ","").lower()# If enter a sentence remove space count,remove case sensitive from upper to lower
    dict={}
    for char in str:
        if char in dict:
            dict[char]+=1
        else:
            dict[char]=1
    return dict    
str=input("Enter a string:")
print(freq_char(str))
'''

#Second largest
'''
def second_max(arr):
    arr=list(set(arr))
    arr.sort()
    return f"Element is {arr[-2]}"

n=int(input("Enter a number:"))
for i in range(n):
    arr=list(map(int,input("Enter values in array:").split(" ")))
    if len(arr)>1:
        print(second_max(arr))
    else:
        print("Array should contain more than one element")
    break
#arr=[3,10,10,4,50,1,50]
#print(second_max(arr))
'''

#Remove duplicates
#using set
'''def remove_duplicates(lst):
    return list(set(lst))
print(remove_duplicates([7,6,9,6,4,7]))
'''

#without set
def remove_duplicates(lst):
    unique=[]
    for item in lst:
        if item not in unique:
            unique.append(item)
    return unique
print(remove_duplicates([2,2,2,2]))

#Largest number in list
'''
def largest_in_list(lst):
    largest=lst[0]
    for i in lst:
        if i>largest:
            largest=i
    return largest
lst=[5,3,4,8,78]
print(largest_in_list(lst))
'''

#Linear search--->Best case O(1),Avg&Worst case O(n)
'''
def linear_search(arr,key):
    index=0
    for i in range(len(arr)):
        if arr[i]==key:
            index=i
            return f"{key} found at index {index}"
    return f"{key} not present in list"
print(linear_search([3,4,2,1,0],2))
'''

#Binary Search --->Time Complexity: O(log n)
'''
def binary_search(arr,key):
    low,high=0,len(arr)-1
    while low<=high:
        mid=(low+high)//2

        if arr[mid]<key:
            low=mid+1
        elif arr[mid]>key:
            high=mid-1
        else:
            return f"{key} found at index {mid}"
        
    return f"{key} not present in list"

print(binary_search([2,4,6,3,9],9))
'''

#Missing number in an array
'''
def missing(arr):
    for i in range(len(arr)):
        if arr[i+1]-arr[i]!=1:
            return i+1+1
        
print(missing([1,2,3,4,5,7]))
'''

#swaping two numbers with out using temp
'''
def swaping(num1,num2):
    num1=num1+num2
    num2=num1-num2
    num1=num1-num2
    return num1,num2

num1=4
num2=5
print(swaping(num1,num2))
'''







